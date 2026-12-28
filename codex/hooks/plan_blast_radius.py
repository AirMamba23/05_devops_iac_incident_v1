#!/usr/bin/env python3
"""Functional Upgrade (DevOps/IaC/Incident v1): plan_blast_radius.py

Parses `terraform show -json <plan.tfplan>` output to quantify blast radius:
- counts create / update / replace / destroy resource changes
- flags destructive changes touching stateful/security-critical resources
- exits 1 with APPROVAL_REQUIRED if any destroy/replace/stateful risk is found
Zero external dependencies.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

CRITICAL_TYPES = ("db_instance", "rds_cluster", "s3_bucket", "ebs_volume", "kms_key", "iam_", "persistent_volume", "sql_database")


def analyze_plan(plan: dict) -> dict[str, object]:
    counts = {"create": 0, "update": 0, "replace": 0, "destroy": 0}
    risky: list[str] = []
    for rc in plan.get("resource_changes", []):
        actions = rc.get("change", {}).get("actions", [])
        rtype = str(rc.get("type", ""))
        addr = str(rc.get("address", rtype))
        if "delete" in actions and "create" in actions:
            counts["replace"] += 1
            if any(k in rtype for k in CRITICAL_TYPES):
                risky.append(f"REPLACE_CRITICAL: {addr}")
        elif "delete" in actions:
            counts["destroy"] += 1
            risky.append(f"DESTROY: {addr}")
        elif "update" in actions:
            counts["update"] += 1
        elif "create" in actions:
            counts["create"] += 1
    return {"counts": counts, "risky": risky}


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: plan_blast_radius.py <plan.json>")
        return 2
    plan = json.loads(Path(argv[1]).resolve().read_text(encoding="utf-8-sig", errors="replace"))
    res = analyze_plan(plan)
    c = res["counts"]
    risky = res["risky"]
    gate = "APPROVAL_REQUIRED" if risky else "OK"
    print(
        f"PLAN_BLAST_RADIUS: {gate} | create={c['create']} | update={c['update']} "
        f"| replace={c['replace']} | destroy={c['destroy']}"
    )
    for r in risky[:15]:
        print(f"  - {r}")
    return 1 if risky else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
