# DevOps, IaC & Incident Response — Playbook & Wissenschaftliche Basis

**Nicht in `CLAUDE.md`/`AGENTS.md` laden.**

## Studien-Grundlage (2025–2026)
- *SynergyRCA* (arXiv Jun 2025): `StateGraph` + `MetaGraph` für asynchrone Kubernetes-Zustände erreichen ~0,90 RCA-Precision.
- *Graph Traversal Agents / ITBench* (arXiv 2026): Deterministische getypte Incident-Graphen schlagen reine Text-Diagnosen deutlich.
- *TriFleetRCA* (arXiv Sep 2026): Zeigt Einfluss des Retrieval-Scopes (Pod/Namespace/Cluster) und Risiko von **poisoned runbooks**.
- *IRCopilot* (arXiv 2025): Trennung von SRE-Rollen (Triage, Containment, Remediation) gegen Kontextverlust.
- *VulInstruct* (arXiv 2025): Spezifikations-geführtes Reasoning mit expliziten Infra-Invarianten gegen gefährliche State-Befehle.

## Startprompts (Copy-Paste)
- **Live-Incident (Read-Only):** `Analysiere diesen Vorfall strikt read-only (keine mutierenden Befehle). Korreliere Pod/Service/Deploy-Graph + letzte Änderungen und liefere Top-3-Hypothesen mit Konfidenz.`
- **IaC-Review:** `Prüfe diesen Terraform-/K8s-/CI-Diff auf Blast Radius, offene CIDR, State-Risiken, gepinnte Digests/SHAs und getesteten Rollback.`
