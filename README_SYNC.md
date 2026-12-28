# DevOps, IaC & Incident Response v1.0 (`05_devops_iac_incident_v1`)

Eigenständiges `L1 -> L2 -> L3 -> L4` Konzept für sichere Infrastruktur-Änderungen (Terraform/K8s/CI) und Read-Only Incident-Triage.

- **Claude:** `claude/` → `~/.claude/` (Windows: `%USERPROFILE%\.claude\`)
- **Codex:** `codex/` → `~/.codex/` & `codex/skills/*` → `~/.agents/skills/` (Windows: `%USERPROFILE%\.codex\` & `%USERPROFILE%\.agents\skills\`)
- **Installer (Dry-Run):** `python3 -B install.py` (Windows: `py -3 -B install.py`)
- **Check:** `python3 -B claude/hooks/ops_health_check.py .` (Windows: `py -3 -B claude\hooks\ops_health_check.py .`)
