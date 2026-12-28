---
name: rollout-and-postmortem
description: "Plan canary rollouts, SLO abort criteria, verified rollback commands, and blameless postmortems. Do NOT use during initial feature prototyping."
---
# Canary Rollout & Blameless Postmortem

1. **Pre-Verify Rollback:** Write down the exact rollback command and confirm state/schema backwards compatibility *before* rollout.
2. **Define SLO Halt Thresholds:** Error rate, p95 latency, saturation, and observation window.
3. **Blameless Postmortem:** Record UTC timeline, trigger vs. root cause, detection gap, and 1–3 concrete preventive guardrails.
