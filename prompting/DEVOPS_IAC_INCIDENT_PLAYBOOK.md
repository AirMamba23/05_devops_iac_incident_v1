# DevOps, IaC & Incident Response — Playbook & Scientific Basis

**Do not load into `CLAUDE.md`/`AGENTS.md`.**

## Research Basis (2025–2026)
- *SynergyRCA* (arXiv Jun 2025): `StateGraph` + `MetaGraph` for asynchronous Kubernetes states achieve ~0.90 RCA precision.
- *Graph Traversal Agents / ITBench* (arXiv 2026): Deterministic typed incident graphs clearly outperform text-only diagnoses.
- *TriFleetRCA* (arXiv Sep 2026): Shows the influence of retrieval scope (pod/namespace/cluster) and the risk of **poisoned runbooks**.
- *IRCopilot* (arXiv 2025): Separation of SRE roles (triage, containment, remediation) to counter context loss.
- *VulInstruct* (arXiv 2025): Specification-guided reasoning with explicit infrastructure invariants to counter dangerous state commands.

## Starter Prompts (Copy-Paste)
- **Live incident (read-only):** `Analyze this incident strictly read-only (no mutating commands). Correlate the pod/service/deploy graph + recent changes and provide the top 3 hypotheses with confidence.`
- **IaC review:** `Check this Terraform/K8s/CI diff for blast radius, open CIDR, state risks, pinned digests/SHAs, and a tested rollback.`
