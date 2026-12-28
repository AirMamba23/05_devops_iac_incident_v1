#!/usr/bin/env python3
"""Self-test canary for iac_safety_guard.py (no git repo required)."""
from __future__ import annotations

import iac_safety_guard as g

BAD = [
    ("deploy.sh", "terraform apply -auto-approve"),
    ("state.sh", "terraform force-unlock abc123"),
    ("k8s.yaml", "image: nginx:latest"),
    ("sg.tf", 'cidr_blocks = ["0.0.0.0/0"]'),
    ("ci.yml", "uses: actions/checkout@v4"),
    ("ci.yml", "npm test || true"),
]
GOOD = [
    ("k8s.yaml", "image: nginx:1.27.3"),
    ("ci.yml", "uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683"),
    ("sg.tf", "# cidr_blocks = ['0.0.0.0/0']"),
]

bad_hits = g.scan_text_lines(BAD)
good_hits = g.scan_text_lines(GOOD)
assert len(bad_hits) == 6, f"expected 6 bad hits, got {len(bad_hits)}: {bad_hits}"
assert len(good_hits) == 0, f"expected 0 good hits, got {len(good_hits)}: {good_hits}"
print("CANARY_05_DEVOPS_IAC: PASS (6/6 bad caught, 0 false positives)")
