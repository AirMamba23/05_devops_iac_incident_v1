---
name: iac-change-safety
description: "Safely review and apply Terraform, OpenTofu, Kubernetes, Helm, and CI/CD infrastructure changes with dry-run plans and blast-radius checks. Do NOT use for app-only refactors."
---
# IaC Change Safety

1. **Dry-Run First:** Require `terraform plan` / `kubectl diff` / Helm dry-run output before proposing any apply.
2. **Flag Replacements & Data Risks:** Highlight destructive resource replacements, PVC/DB changes, public ingress exposure, and cost deltas.
3. **Require Explicit Human Gate:** Never auto-approve applies or mutate state (`force-unlock`, `state rm`, `-refresh-only`).
4. **Pin Everything:** Use immutable container digests/tags and pinned CI action SHAs; fail closed (`set -euo pipefail`).
