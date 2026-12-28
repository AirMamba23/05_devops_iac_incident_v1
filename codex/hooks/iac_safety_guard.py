#!/usr/bin/env python3
"""L1 Guard (DevOps/IaC/Incident v1): iac_safety_guard.py

Scans working diff, staged diff, and untracked files for:
- terraform apply/destroy -auto-approve & dangerous state commands
- destructive kubectl deletes
- unpinned container ':latest' tags
- open CIDR ingress (0.0.0.0/0)
- unpinned GitHub Actions (@main / @master / @vN instead of 40-char SHA)
- swallowed CI errors (|| true) & hardcoded secrets
Zero external dependencies.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

COMMENT_PREFIXES = ("#", "//")
CODE_EXTS = {".tf", ".tfvars", ".yml", ".yaml", ".json", ".sh", ".ps1", ".hcl"}
RULES = [
    ("TF_AUTO_APPROVE", re.compile(r"terraform\s+(?:apply|destroy)\b[^\n]*-auto-approve", re.I)),
    ("TF_DANGEROUS_STATE", re.compile(r"terraform\s+(?:force-unlock|state\s+rm|apply\s+-refresh-only)\b", re.I)),
    ("K8S_DESTRUCTIVE", re.compile(r"kubectl\s+delete\s+(?:ns|namespace|all|pvc|pv|deployment)\b", re.I)),
    ("UNPINNED_IMAGE_LATEST", re.compile(r"image:\s*['\"]?[^\s'\"]+:latest\b", re.I)),
    ("OPEN_CIDR_INGRESS", re.compile(r"0\.0\.0\.0/0")),
    ("UNPINNED_GH_ACTION", re.compile(r"\buses:\s*[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+@(?:main|master|v[0-9]+(?:\.[0-9]+)*)\s*$", re.I)),
    ("SWALLOWED_CI_ERROR", re.compile(r"\|\|\s*true\b")),
    ("POSSIBLE_SECRET", re.compile(r"(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][A-Za-z0-9_./+-]{16,}['\"]", re.I)),
]


def collect_added_lines(repo: Path) -> list[tuple[str, str]]:
    lines: list[tuple[str, str]] = []
    for cmd in (["git", "diff", "-U0"], ["git", "diff", "--cached", "-U0"]):
        try:
            r = subprocess.run(cmd, cwd=repo, capture_output=True, text=True, check=False)
            if r.returncode != 0:
                continue
        except OSError:
            continue
        cur = "<diff>"
        for ln in r.stdout.splitlines():
            if ln.startswith("+++ b/"):
                cur = ln[6:].strip()
            elif ln.startswith("+") and not ln.startswith("+++"):
                lines.append((cur, ln[1:]))
    try:
        u = subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], cwd=repo, capture_output=True, text=True, check=False)
        if u.returncode == 0:
            for rel in u.stdout.splitlines():
                rel = rel.strip()
                p = repo / rel
                if p.is_file() and p.suffix.lower() in CODE_EXTS and p.stat().st_size <= 200_000:
                    for txt in p.read_text(encoding="utf-8", errors="ignore").splitlines():
                        lines.append((rel, txt))
    except OSError:
        pass
    return lines


def check_shell_strict_mode(repo: Path) -> list[str]:
    findings: list[str] = []
    try:
        u = subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], cwd=repo, capture_output=True, text=True, check=False)
        if u.returncode != 0:
            return findings
        for rel in u.stdout.splitlines():
            rel = rel.strip()
            p = repo / rel
            if p.is_file() and p.suffix.lower() == ".sh":
                txt = p.read_text(encoding="utf-8", errors="ignore")
                if "set -euo pipefail" not in txt:
                    findings.append(f"[MISSING_STRICT_BASH] {rel}: missing 'set -euo pipefail'")
    except OSError:
        pass
    return findings


def scan_text_lines(lines: list[tuple[str, str]]) -> list[str]:
    findings: list[str] = []
    for loc, raw in lines:
        if loc.endswith(".md"):
            continue
        s = raw.strip()
        if not s or s.startswith(COMMENT_PREFIXES):
            continue
        for label, rx in RULES:
            if rx.search(s):
                findings.append(f"[{label}] {loc}: {s[:100]}")
    return findings


def main(argv: list[str]) -> int:
    repo = Path(argv[1]).resolve() if len(argv) > 1 else Path.cwd().resolve()
    findings = scan_text_lines(collect_added_lines(repo)) + check_shell_strict_mode(repo)
    if findings:
        print(f"IAC_SAFETY_GUARD: BLOCK ({len(findings)} finding(s))")
        for f in findings:
            print(f"  - {f}")
        return 1
    print("IAC_SAFETY_GUARD: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
