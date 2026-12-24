#!/usr/bin/env python3
"""Validate canonical PaxSilica knowledge-graph CSV tables with strict epistemic guards."""

from __future__ import annotations

import argparse
import csv
import datetime
import math
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

REDIRECT_HOST_SUBSTR = "vertexaisearch.cloud.google.com/grounding-api-redirect"
LOCATOR_TOKEN_RE = re.compile(r"^(DOC|SRC)-[A-Za-z0-9-]+([#@][^\s|]+)$")

PRIMARY_ELIGIBLE_SOURCE_TYPES: Set[str] = {
    "official_document",
    "diplomatic_note",
    "legislation",
    "court_ruling",
    "regulatory_filing",
    "briefing_transcript",
    "official_statement",
    "dataset",
}

NON_AUTHORITATIVE_SOURCE_TYPES: Set[str] = {"social_post", "other"}
WEAK_EVIDENCE_TYPES: Set[str] = {"allegation", "speculation", "value_judgment"}

ACTOR_NODE_TYPES: Set[str] = {"entity", "country", "stakeholder"}
RELATION_ALLOWED_FROM: Dict[str, Set[str]] = {
    "PROPOSED": ACTOR_NODE_TYPES | {"document"},
    "TRANSMITTED": ACTOR_NODE_TYPES | {"document"},
    "SIGNED": ACTOR_NODE_TYPES,
    "OPERATES": ACTOR_NODE_TYPES,
    "FUNDS": ACTOR_NODE_TYPES | {"investment"},
    "COMMITS_TO": ACTOR_NODE_TYPES | {"document"},
    "REGULATES": ACTOR_NODE_TYPES | {"document"},
    "PARTICIPATES_IN": ACTOR_NODE_TYPES,
    "SUPERSEDES": {"document", "event", "claim"},
    "AMENDS": {"document", "entity"},
}

TABLE_SPECS: Dict[str, Dict[str, object]] = {
    "sources.csv": {
        "id_col": "source_id",
        "prefix": "SRC-",
        "node_type": "source",
        "columns": [
            "source_id",
            "title",
            "author",
            "publisher",
            "url",
            "archive_url",
            "published_at",
            "accessed_at",
            "source_type",
            "verification_status",
            "language",
            "upstream_id",
            "local_pdf_path",
            "sha256",
            "limitations",
        ],
        "required": ["source_id", "title", "url", "accessed_at", "source_type", "verification_status"],
        "date_cols": ["published_at", "accessed_at"],
        "numeric_cols": [],
    },
    "entities.csv": {
        "id_col": "entity_id",
        "prefix": "ENT-",
        "node_type": "entity",
        "columns": [
            "entity_id",
            "name",
            "entity_type",
            "jurisdiction",
            "role_summary",
            "aliases",
            "as_of",
            "run_ref",
            "verified_by",
            "last_verified",
            "source_ids",
        ],
        "required": ["entity_id", "name", "entity_type", "as_of", "source_ids"],
        "date_cols": ["as_of", "last_verified"],
        "numeric_cols": [],
    },
    "documents.csv": {
        "id_col": "document_id",
        "prefix": "DOC-",
        "node_type": "document",
        "columns": [
            "document_id",
            "title",
            "issuer_entity_id",
            "parties",
            "document_date",
            "effective_date",
            "stage",
            "legal_force",
            "clause_index",
            "obligations",
            "money_terms",
            "missing_items",
            "supersedes_doc_id",
            "local_pdf_path",
            "local_text_path",
            "sha256",
            "run_ref",
            "verified_by",
            "last_verified",
            "source_ids",
        ],
        "required": ["document_id", "title", "stage", "source_ids"],
        "date_cols": ["document_date", "effective_date", "last_verified"],
        "numeric_cols": [],
    },
    "projects.csv": {
        "id_col": "project_id",
        "prefix": "PRJ-",
        "node_type": "project",
        "columns": [
            "project_id",
            "name",
            "site",
            "jurisdiction",
            "operator_entity_id",
            "stage",
            "capacity",
            "unit",
            "pax_silica_link_type",
            "as_of",
            "run_ref",
            "verified_by",
            "last_verified",
            "source_ids",
            "notes",
        ],
        "required": ["project_id", "name", "stage", "pax_silica_link_type", "as_of", "source_ids"],
        "date_cols": ["as_of", "last_verified"],
        "numeric_cols": ["capacity"],
    },
    "investments.csv": {
        "id_col": "investment_id",
        "prefix": "INV-",
        "node_type": "investment",
        "columns": [
            "investment_id",
            "project_id",
            "investor_entity_id",
            "amount",
            "currency",
            "fx_date",
            "amount_basis",
            "double_count_group",
            "stage",
            "as_of",
            "overlap_notes",
            "run_ref",
            "verified_by",
            "last_verified",
            "source_ids",
        ],
        "required": ["investment_id", "amount_basis", "stage", "as_of", "source_ids"],
        "date_cols": ["fx_date", "as_of", "last_verified"],
        "numeric_cols": ["amount"],
    },
    "events.csv": {
        "id_col": "event_id",
        "prefix": "EVT-",
        "node_type": "event",
        "columns": [
            "event_id",
            "event_date",
            "publication_date",
            "place",
            "actors",
            "category",
            "event",
            "significance",
            "status",
            "confidence",
            "superseding_event_id",
            "run_ref",
            "verified_by",
            "last_verified",
            "source_ids",
        ],
        "required": ["event_id", "event_date", "event", "confidence", "source_ids"],
        "date_cols": ["event_date", "publication_date", "last_verified"],
        "numeric_cols": [],
    },
    "claims.csv": {
        "id_col": "claim_id",
        "prefix": "CLM-",
        "node_type": "claim",
        "columns": [
            "claim_id",
            "claim",
            "topic",
            "place",
            "as_of",
            "evidence_type",
            "verdict",
            "confidence",
            "origin_source_id",
            "first_seen",
            "source_ids",
            "locators",
            "counterevidence",
            "uncertainty",
            "revision_trigger",
            "superseded_by",
            "run_ref",
            "verified_by",
            "last_verified",
        ],
        "required": [
            "claim_id",
            "claim",
            "topic",
            "as_of",
            "evidence_type",
            "verdict",
            "confidence",
            "source_ids",
            "locators",
            "counterevidence",
            "uncertainty",
            "revision_trigger",
        ],
        "date_cols": ["as_of", "first_seen", "last_verified"],
        "numeric_cols": [],
    },
    "countries.csv": {
        "id_col": "country_id",
        "prefix": "CTY-",
        "node_type": "country",
        "columns": [
            "country_id",
            "country",
            "region",
            "role",
            "role_date",
            "counterparty_type",
            "agreement_type",
            "land_ha",
            "committed_capex_usd_m",
            "contributions",
            "benefits",
            "safeguards",
            "risks",
            "protest_or_scrutiny",
            "as_of",
            "run_ref",
            "verified_by",
            "last_verified",
            "source_ids",
        ],
        "required": ["country_id", "country", "region", "role", "counterparty_type", "as_of", "source_ids"],
        "date_cols": ["role_date", "as_of", "last_verified"],
        "numeric_cols": ["land_ha", "committed_capex_usd_m"],
    },
    "stakeholders.csv": {
        "id_col": "stakeholder_id",
        "prefix": "STK-",
        "node_type": "stakeholder",
        "columns": [
            "stakeholder_id",
            "organization",
            "category",
            "position",
            "demands",
            "documented_interests",
            "renegotiation_openness",
            "as_of",
            "run_ref",
            "verified_by",
            "last_verified",
            "source_ids",
        ],
        "required": ["stakeholder_id", "organization", "category", "position", "as_of", "source_ids"],
        "date_cols": ["as_of", "last_verified"],
        "numeric_cols": [],
    },
    "open_questions.csv": {
        "id_col": "question_id",
        "prefix": "QST-",
        "node_type": "open_question",
        "columns": [
            "question_id",
            "question",
            "topic",
            "why_it_matters",
            "needed_record",
            "custodian",
            "access_blocker",
            "last_checked",
            "status",
            "related_ids",
        ],
        "required": ["question_id", "question", "topic", "needed_record", "last_checked", "status"],
        "date_cols": ["last_checked"],
        "numeric_cols": [],
    },
    "edges.csv": {
        "id_col": "edge_id",
        "prefix": "EDG-",
        "node_type": "edge",
        "columns": [
            "edge_id",
            "from_id",
            "relation",
            "to_id",
            "certainty",
            "as_of",
            "source_ids",
            "locator",
            "run_ref",
            "verified_by",
            "last_verified",
            "notes",
        ],
        "required": ["edge_id", "from_id", "relation", "to_id", "certainty", "as_of", "source_ids", "locator"],
        "date_cols": ["as_of", "last_verified"],
        "numeric_cols": [],
    },
}

ENUMS: Dict[str, Set[str]] = {
    "source_type": PRIMARY_ELIGIBLE_SOURCE_TYPES
    | {"academic_paper", "think_tank", "news_reporting", "advocacy_report", "social_post", "video_transcript", "other"},
    "verification_status": {"primary", "verified_secondary", "unverified", "disputed", "blocked_access"},
    "stage": {
        "ambition",
        "proposal",
        "negotiation",
        "signed",
        "legally_effective",
        "funded",
        "disbursed",
        "under_construction",
        "operational",
        "measured_outcome",
        "stalled",
        "rejected",
        "superseded",
        "withdrawn",
        "unknown",
    },
    "amount_basis": {
        "announced",
        "expression_of_interest",
        "binding_commitment",
        "approved_budget",
        "disbursed",
        "fiscal_estimate",
        "unknown",
    },
    "country_role": {
        "founding_signatory",
        "signatory",
        "partner",
        "observer",
        "attendee",
        "non_signatory_benchmark",
        "declined",
    },
    "counterparty_type": {"gov_to_gov", "gov_to_company", "multilateral", "mixed", "none", "unknown"},
    "pax_silica_link_type": {"explicit", "indirect", "conjectural"},
    "evidence_type": {
        "verified_fact",
        "documented_proposal",
        "official_statement",
        "contractual_commitment",
        "independent_estimate",
        "inference",
        "allegation",
        "speculation",
        "value_judgment",
    },
    "verdict": {
        "supported",
        "mixed",
        "misleading",
        "false",
        "outdated",
        "insufficient_evidence",
        "unverified",
    },
    "confidence": {"high", "medium", "low"},
    "certainty": {"verified", "documented_proposal", "indirect", "disputed", "conjectural"},
    "question_status": {"open", "blocked", "partially_answered", "answered", "superseded"},
    "relation": {
        "PROPOSED",
        "TRANSMITTED",
        "SIGNED",
        "SUPERSEDES",
        "AMENDS",
        "LOCATED_IN",
        "OVERLAPS",
        "REGULATES",
        "OPERATES",
        "FUNDS",
        "COMMITS_TO",
        "IMPACTS",
        "DISPLACES_RISK",
        "SUPPORTS",
        "OPPOSES",
        "DISPUTES",
        "CONTRADICTS",
        "CITES",
        "DERIVED_FROM",
        "PARTICIPATES_IN",
        "COMPARABLE_TO",
        "DEPENDS_ON",
        "ANSWERS",
        "BLOCKS",
    },
}


def split_refs(value: str) -> List[str]:
    return [part.strip() for part in value.split("|") if part.strip()]


def is_valid_iso_date(val: str) -> bool:
    parts = val.split("-")
    try:
        if len(parts) == 1 and len(parts[0]) == 4:
            year = int(parts[0])
            return 1800 <= year <= 2100
        if len(parts) == 2 and len(parts[0]) == 4 and len(parts[1]) == 2:
            datetime.date(int(parts[0]), int(parts[1]), 1)
            return True
        if len(parts) == 3 and len(parts[0]) == 4 and len(parts[1]) == 2 and len(parts[2]) == 2:
            datetime.date.fromisoformat(val)
            return True
    except ValueError:
        return False
    return False


def parse_number(val: str) -> Optional[float]:
    try:
        num = float(val)
    except ValueError:
        return None
    if math.isnan(num) or math.isinf(num):
        return None
    return num


def resolve_upstream_root(source_id: str, sources_by_id: Dict[str, Dict[str, str]]) -> Tuple[Optional[str], bool]:
    """Walk upstream_id pointers to the root source_id. Returns (root_id, has_cycle)."""
    visited: Set[str] = set()
    cur = source_id
    while True:
        if cur in visited:
            return None, True
        visited.add(cur)
        row = sources_by_id.get(cur)
        if row is None:
            return None, False
        nxt = row.get("upstream_id", "")
        if not nxt:
            return cur, False
        cur = nxt


def load_csv(path: Path) -> Tuple[List[str], List[Dict[str, str]]]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        header = list(reader.fieldnames or [])
        rows = [{k: (v.strip() if isinstance(v, str) else "") for k, v in row.items()} for row in reader]
    return header, rows


def validate_graph(repo_root: Path) -> Tuple[List[str], Dict[str, int]]:
    graph_dir = repo_root / "graph"
    errors: List[str] = []
    loaded: Dict[str, List[Dict[str, str]]] = {}
    id_sets: Dict[str, Set[str]] = {}
    node_types_by_id: Dict[str, str] = {}
    counts: Dict[str, int] = {}

    for filename, spec in TABLE_SPECS.items():
        path = graph_dir / filename
        if not path.is_file():
            errors.append(f"Missing required graph table: {path}")
            continue
        header, rows = load_csv(path)
        expected_cols = spec["columns"]
        if header != expected_cols:
            errors.append(
                f"{filename}: header mismatch.\n  expected: {expected_cols}\n  observed: {header}"
            )
            continue

        loaded[filename] = rows
        counts[filename] = len(rows)
        id_col = str(spec["id_col"])
        prefix = str(spec["prefix"])
        ntype = str(spec["node_type"])
        seen: Set[str] = set()

        for idx, row in enumerate(rows, start=2):
            row_id = row[id_col]
            if not row_id:
                errors.append(f"{filename}:{idx}: blank primary key '{id_col}'")
                continue
            if not row_id.startswith(prefix):
                errors.append(f"{filename}:{idx}: '{row_id}' must start with '{prefix}'")
            if row_id in seen:
                errors.append(f"{filename}:{idx}: duplicate ID '{row_id}'")
            seen.add(row_id)
            if filename != "edges.csv":
                node_types_by_id[row_id] = ntype

            for req_col in spec["required"]:
                if not row.get(str(req_col), ""):
                    errors.append(f"{filename}:{idx} ({row_id}): required column '{req_col}' is blank")

            for date_col in spec["date_cols"]:
                val = row.get(str(date_col), "")
                if val and not is_valid_iso_date(val):
                    errors.append(
                        f"{filename}:{idx} ({row_id}): invalid calendar ISO date '{val}' in '{date_col}'"
                    )

            for num_col in spec["numeric_cols"]:
                val = row.get(str(num_col), "")
                if val:
                    parsed = parse_number(val)
                    if parsed is None:
                        errors.append(
                            f"{filename}:{idx} ({row_id}): numeric column '{num_col}' has non-numeric value '{val}' (leave blank if unknown)"
                        )
                    elif parsed < 0:
                        errors.append(
                            f"{filename}:{idx} ({row_id}): numeric column '{num_col}' cannot be negative ('{val}')"
                        )

        id_sets[filename] = seen

    sources_rows = loaded.get("sources.csv", [])
    sources_by_id = {row["source_id"]: row for row in sources_rows if row.get("source_id")}
    sources_ids = id_sets.get("sources.csv", set())
    entities_ids = id_sets.get("entities.csv", set())
    documents_ids = id_sets.get("documents.csv", set())
    projects_ids = id_sets.get("projects.csv", set())
    events_ids = id_sets.get("events.csv", set())
    claims_ids = id_sets.get("claims.csv", set())
    all_node_ids = set(node_types_by_id.keys())

    # 1. Sources: enums, primary eligibility, redirect ban, multi-hop upstream cycle check
    for idx, row in enumerate(sources_rows, start=2):
        sid = row["source_id"]
        stype = row["source_type"]
        vstatus = row["verification_status"]
        if stype not in ENUMS["source_type"]:
            errors.append(f"sources.csv:{idx} ({sid}): invalid source_type '{stype}'")
        if vstatus not in ENUMS["verification_status"]:
            errors.append(f"sources.csv:{idx} ({sid}): invalid verification_status '{vstatus}'")
        if vstatus == "primary" and stype not in PRIMARY_ELIGIBLE_SOURCE_TYPES:
            errors.append(
                f"sources.csv:{idx} ({sid}): verification_status='primary' not allowed for source_type='{stype}'"
            )
        if REDIRECT_HOST_SUBSTR in row["url"]:
            errors.append(
                f"sources.csv:{idx} ({sid}): unresolved search redirect URL must be unwrapped to canonical target"
            )
        if row["upstream_id"]:
            if row["upstream_id"] == sid:
                errors.append(f"sources.csv:{idx} ({sid}): upstream_id cannot reference itself")
            elif row["upstream_id"] not in sources_ids:
                errors.append(f"sources.csv:{idx} ({sid}): unknown upstream_id '{row['upstream_id']}'")
            else:
                _, has_cycle = resolve_upstream_root(sid, sources_by_id)
                if has_cycle:
                    errors.append(f"sources.csv:{idx} ({sid}): circular upstream_id chain detected")
        if row["local_pdf_path"] and not (repo_root / row["local_pdf_path"]).is_file():
            errors.append(
                f"sources.csv:{idx} ({sid}): local_pdf_path does not exist: {row['local_pdf_path']}"
            )

    # 2. Documents
    for idx, row in enumerate(loaded.get("documents.csv", []), start=2):
        did = row["document_id"]
        if row["stage"] not in ENUMS["stage"]:
            errors.append(f"documents.csv:{idx} ({did}): invalid stage '{row['stage']}'")
        if row["issuer_entity_id"] and row["issuer_entity_id"] not in entities_ids:
            errors.append(
                f"documents.csv:{idx} ({did}): unknown issuer_entity_id '{row['issuer_entity_id']}'"
            )
        if row["supersedes_doc_id"]:
            if row["supersedes_doc_id"] == did:
                errors.append(f"documents.csv:{idx} ({did}): supersedes_doc_id cannot reference itself")
            elif row["supersedes_doc_id"] not in documents_ids:
                errors.append(
                    f"documents.csv:{idx} ({did}): unknown supersedes_doc_id '{row['supersedes_doc_id']}'"
                )
        for path_col in ("local_pdf_path", "local_text_path"):
            if row[path_col] and not (repo_root / row[path_col]).is_file():
                errors.append(f"documents.csv:{idx} ({did}): {path_col} does not exist: {row[path_col]}")

    # 3. Projects
    for idx, row in enumerate(loaded.get("projects.csv", []), start=2):
        pid = row["project_id"]
        if row["stage"] not in ENUMS["stage"]:
            errors.append(f"projects.csv:{idx} ({pid}): invalid stage '{row['stage']}'")
        if row["pax_silica_link_type"] not in ENUMS["pax_silica_link_type"]:
            errors.append(
                f"projects.csv:{idx} ({pid}): invalid pax_silica_link_type '{row['pax_silica_link_type']}'"
            )
        if row["operator_entity_id"] and row["operator_entity_id"] not in entities_ids:
            errors.append(
                f"projects.csv:{idx} ({pid}): unknown operator_entity_id '{row['operator_entity_id']}'"
            )
        if row["capacity"] and not row["unit"]:
            errors.append(f"projects.csv:{idx} ({pid}): capacity provided without unit")

    # 4. Investments (unknown != 0)
    for idx, row in enumerate(loaded.get("investments.csv", []), start=2):
        iid = row["investment_id"]
        if row["amount_basis"] not in ENUMS["amount_basis"]:
            errors.append(f"investments.csv:{idx} ({iid}): invalid amount_basis '{row['amount_basis']}'")
        if row["stage"] not in ENUMS["stage"]:
            errors.append(f"investments.csv:{idx} ({iid}): invalid stage '{row['stage']}'")
        if row["project_id"] and row["project_id"] not in projects_ids:
            errors.append(f"investments.csv:{idx} ({iid}): unknown project_id '{row['project_id']}'")
        if row["investor_entity_id"] and row["investor_entity_id"] not in entities_ids:
            errors.append(
                f"investments.csv:{idx} ({iid}): unknown investor_entity_id '{row['investor_entity_id']}'"
            )
        if row["amount"]:
            val = parse_number(row["amount"])
            if val is not None and val == 0 and not row["overlap_notes"]:
                errors.append(
                    f"investments.csv:{idx} ({iid}): amount='0' requires explicit explanation in overlap_notes (leave blank if unknown)"
                )
            if not row["currency"]:
                errors.append(f"investments.csv:{idx} ({iid}): amount provided without currency")

    # 5. Events
    for idx, row in enumerate(loaded.get("events.csv", []), start=2):
        eid = row["event_id"]
        if row["confidence"] not in ENUMS["confidence"]:
            errors.append(f"events.csv:{idx} ({eid}): invalid confidence '{row['confidence']}'")
        if row["superseding_event_id"]:
            if row["superseding_event_id"] == eid:
                errors.append(f"events.csv:{idx} ({eid}): superseding_event_id cannot reference itself")
            elif row["superseding_event_id"] not in events_ids:
                errors.append(
                    f"events.csv:{idx} ({eid}): unknown superseding_event_id '{row['superseding_event_id']}'"
                )

    # 6. Claims (evidence-verdict consistency + structured locators + root echo counting)
    for idx, row in enumerate(loaded.get("claims.csv", []), start=2):
        cid = row["claim_id"]
        etype = row["evidence_type"]
        verdict = row["verdict"]
        conf = row["confidence"]
        if etype not in ENUMS["evidence_type"]:
            errors.append(f"claims.csv:{idx} ({cid}): invalid evidence_type '{etype}'")
        if verdict not in ENUMS["verdict"]:
            errors.append(f"claims.csv:{idx} ({cid}): invalid verdict '{verdict}'")
        if conf not in ENUMS["confidence"]:
            errors.append(f"claims.csv:{idx} ({cid}): invalid confidence '{conf}'")
        if row["origin_source_id"] and row["origin_source_id"] not in sources_ids:
            errors.append(
                f"claims.csv:{idx} ({cid}): unknown origin_source_id '{row['origin_source_id']}'"
            )
        if row["superseded_by"]:
            if row["superseded_by"] == cid:
                errors.append(f"claims.csv:{idx} ({cid}): superseded_by cannot reference itself")
            elif row["superseded_by"] not in claims_ids:
                errors.append(f"claims.csv:{idx} ({cid}): unknown superseded_by '{row['superseded_by']}'")

        # Locator syntax validation
        loc_tokens = split_refs(row["locators"])
        for tok in loc_tokens:
            if not LOCATOR_TOKEN_RE.match(tok):
                errors.append(
                    f"claims.csv:{idx} ({cid}): locator '{tok}' must follow structured format like 'DOC-001#p2' or 'SRC-001@para3'"
                )
            else:
                target_ref = re.split(r"[#@]", tok, maxsplit=1)[0]
                if target_ref not in documents_ids and target_ref not in sources_ids:
                    errors.append(
                        f"claims.csv:{idx} ({cid}): locator '{tok}' references unknown ID '{target_ref}'"
                    )

        # Evidence-verdict grounding check
        srefs = split_refs(row["source_ids"])
        linked_sources = [sources_by_id[s] for s in srefs if s in sources_by_id]
        if verdict in {"supported", "false"} and conf == "high":
            if etype in WEAK_EVIDENCE_TYPES:
                errors.append(
                    f"claims.csv:{idx} ({cid}): high-confidence '{verdict}' claim cannot have evidence_type='{etype}'"
                )
            has_primary = any(s["verification_status"] == "primary" for s in linked_sources)
            substantive_roots: Set[str] = set()
            for s in linked_sources:
                if s["verification_status"] in {"unverified", "blocked_access"}:
                    continue
                if s["source_type"] in NON_AUTHORITATIVE_SOURCE_TYPES:
                    continue
                root, has_cycle = resolve_upstream_root(s["source_id"], sources_by_id)
                if root and not has_cycle:
                    substantive_roots.add(root)
            if not has_primary and len(substantive_roots) < 2:
                errors.append(
                    f"claims.csv:{idx} ({cid}): high-confidence '{verdict}' claim requires >=1 primary source or >=2 independent non-social upstream roots (found {len(substantive_roots)})"
                )

    # 7. Countries
    for idx, row in enumerate(loaded.get("countries.csv", []), start=2):
        ctyid = row["country_id"]
        if row["role"] not in ENUMS["country_role"]:
            errors.append(f"countries.csv:{idx} ({ctyid}): invalid role '{row['role']}'")
        if row["counterparty_type"] not in ENUMS["counterparty_type"]:
            errors.append(
                f"countries.csv:{idx} ({ctyid}): invalid counterparty_type '{row['counterparty_type']}'"
            )

    # 8. Open questions
    for idx, row in enumerate(loaded.get("open_questions.csv", []), start=2):
        qid = row["question_id"]
        if row["status"] not in ENUMS["question_status"]:
            errors.append(f"open_questions.csv:{idx} ({qid}): invalid status '{row['status']}'")
        for rel_id in split_refs(row["related_ids"]):
            if rel_id not in all_node_ids:
                errors.append(f"open_questions.csv:{idx} ({qid}): unknown related_id '{rel_id}'")

    # 9. Edges (domain checks + locator format + certainty grounding)
    for idx, row in enumerate(loaded.get("edges.csv", []), start=2):
        edg_id = row["edge_id"]
        rel = row["relation"]
        cert = row["certainty"]
        from_id = row["from_id"]
        to_id = row["to_id"]
        if rel not in ENUMS["relation"]:
            errors.append(f"edges.csv:{idx} ({edg_id}): invalid relation '{rel}'")
        if cert not in ENUMS["certainty"]:
            errors.append(f"edges.csv:{idx} ({edg_id}): invalid certainty '{cert}'")
        if from_id not in all_node_ids:
            errors.append(f"edges.csv:{idx} ({edg_id}): unknown from_id '{from_id}'")
        if to_id not in all_node_ids:
            errors.append(f"edges.csv:{idx} ({edg_id}): unknown to_id '{to_id}'")
        if from_id and from_id == to_id:
            errors.append(f"edges.csv:{idx} ({edg_id}): self-loop not allowed on '{from_id}'")
        if rel in RELATION_ALLOWED_FROM and from_id in node_types_by_id:
            from_type = node_types_by_id[from_id]
            if from_type not in RELATION_ALLOWED_FROM[rel]:
                errors.append(
                    f"edges.csv:{idx} ({edg_id}): relation '{rel}' cannot originate from node type '{from_type}' ({from_id})"
                )
        for tok in split_refs(row["locator"]):
            if not LOCATOR_TOKEN_RE.match(tok):
                errors.append(
                    f"edges.csv:{idx} ({edg_id}): locator '{tok}' must follow structured format like 'DOC-001#p2' or 'SRC-001@para3'"
                )
            else:
                target_ref = re.split(r"[#@]", tok, maxsplit=1)[0]
                if target_ref not in documents_ids and target_ref not in sources_ids:
                    errors.append(
                        f"edges.csv:{idx} ({edg_id}): locator '{tok}' references unknown ID '{target_ref}'"
                    )
        if cert == "verified":
            srefs = split_refs(row["source_ids"])
            linked_sources = [sources_by_id[s] for s in srefs if s in sources_by_id]
            has_grounded = any(
                s["verification_status"] in {"primary", "verified_secondary"}
                and s["source_type"] not in NON_AUTHORITATIVE_SOURCE_TYPES
                for s in linked_sources
            )
            if not has_grounded:
                errors.append(
                    f"edges.csv:{idx} ({edg_id}): certainty='verified' requires at least one primary or verified_secondary non-social source"
                )

    # 10. Cross-table source_ids validation
    for filename, rows in loaded.items():
        if filename in ("sources.csv", "open_questions.csv"):
            continue
        id_col = str(TABLE_SPECS[filename]["id_col"])
        for idx, row in enumerate(rows, start=2):
            refs = split_refs(row.get("source_ids", ""))
            for sref in refs:
                if sref not in sources_ids:
                    errors.append(
                        f"{filename}:{idx} ({row[id_col]}): unknown source_id reference '{sref}'"
                    )

    return errors, counts


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate PaxSilica canonical graph CSV tables.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory",
    )
    args = parser.parse_args()

    errors, counts = validate_graph(args.root)
    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    total_rows = sum(counts.values())
    print(f"OK: {len(counts)} canonical graph tables valid ({total_rows} total rows).")
    for fname, cnt in counts.items():
        print(f"  {fname:20s} {cnt}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
