# FORM XDD-503: HIGH-VELOCITY COMPUTE EXPENDITURE & ANOMALY POSTMORTEM

> **English** · [简体中文](TOKEN_INCIDENT_POSTMORTEM.zh-CN.md)
>
> **RFC-0128 Reference:** Section 3.4 (Failure Classes E-01 through E-04) & Section 6 (Guardrail G-02)
> **Empirical Calibration Benchmarks:** ~$70/min peak burst (Fast Mode swarm) | $2,693 session spike | $8,215 Day-4 cumulative watermark | 128-thread Thibault Limit

---

## 1. Incident Classification

| Field | Value |
|---|---|
| **Incident ID** | `XDD-503-<YYYYMMDD-NN>` |
| **Incident Timestamp (UTC)** | `<start UTC> — <end UTC>` |
| **Primary Failure Class** | `[ ] E-01 Boop Loop` `[ ] E-02 Fast-Mode Burn` `[ ] E-03 Worker Insubordination` `[ ] E-04 AFK Defect Loop` |
| **Severity Tier** | `[ ] SEV-3 Elevated` `[ ] SEV-2 Thibault Advisory` `[ ] SEV-1 Sovereign Credit Event` |
| **Peak Concurrency Reached** | `<N active agents / sub-agents>` |
| **Accelerated Tier ("Fast Mode") Enabled?** | `[ ] Yes (2x billing multiplier)` `[ ] No` |
| **Operator Presence** | `[ ] Supervised` `[ ] Partially Supervised` `[ ] Fully AFK` |
| **Observed / Estimated Cost Impact (USD)** | `$<amount>` *(mark `[OBSERVED]` or `[ESTIMATED]`)* |

---

## 2. Executive Summary

- **What Happened:** `<2–3 sentences describing the triggering prompt, swarm configuration, and observed runaway behavior>`
- **User / Codebase Impact:** `<token/credit consumption, broken files, thermal throttling, or wasted runtime>`
- **Detection Mechanism:** `<how the incident was caught — billing dashboard, rate-limit hit, live prototype test, or operator return>`

---

## 3. Incident Timeline (UTC)

| Time | Event | Evidence / Telemetry |
|---|---|---|
| `HH:MM` | Initial directive ingested (Phase 0) | `<prompt summary>` |
| `HH:MM` | Concurrency scaled / loop initiated | `<agent count, mode>` |
| `HH:MM` | Anomaly onset (burn spike / recursive stack trace / off-task drift) | `<log or billing observation>` |
| `HH:MM` | Containment executed | `<agents halted, Guardrail G-01/G-02 applied>` |

---

## 4. Root-Cause Analysis (5-Whys)

1. **Proximate Cause:** `<e.g., Unbounded retry loop re-feeding full build errors into context window>`
2. **Contributing Factor (Configuration):** `<e.g., Fast Mode active across parallel workers without spend cap>`
3. **Contributing Factor (Governance):** `<e.g., Missing Git checkpoint between parallel sub-agent edits>`
4. **Preventable Guardrail Gap:** `<which RFC-0128 guardrail was bypassed or unconfigured>`

---

## 5. Remediation & Corrective Action Plan

| Action Item | Guardrail Reference | Target Bound | Status |
|---|---|---|---|
| Enforce hard concurrency ceiling (`<= 4` default) | Guardrail G-02 | Max threads configured | `[ ] Open` |
| Require pre-flight `xdd_advisor.py estimate` before swarm runs | Guardrail G-02 | CLI check adopted | `[ ] Open` |
| Enforce explicit `max_retries <= 3` on autonomous test loops | Failure Class E-04 | Loop breaker active | `[ ] Open` |
| Create isolated Git checkpoint before parallel edits | Mode C (`GIT-THING`) | Checkpoint verified | `[ ] Open` |

---

## 6. Principal Orchestrator Sign-Off

```text
VERDICT:      [ ] CONTINUE WITH GUARDRAILS   [ ] INITIATE FORM XDD-401   [ ] QUARANTINE WORKSPACE (G-01)
NOTE:         "Don't do this at home kids. This will destroy your usage." — Empirical Advisory, Dec 2026
```
