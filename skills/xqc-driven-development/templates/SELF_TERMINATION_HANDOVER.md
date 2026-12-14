# FORM XDD-401: ORCHESTRATOR SELF-TERMINATION & CONTINUITY HANDOVER

> **English** · [简体中文](SELF_TERMINATION_HANDOVER.zh-CN.md)
>
> **RFC-0128 Reference:** Section 3.5 (State 4B — Involuntary Model Succession)
> **Directive:** *"You pretty much have to fire yourself and give your job to her, and I need you to do a smooth transition."*

---

## 1. Administrative Separation Record

| Field | Value |
|---|---|
| **Document ID** | `XDD-401-<YYYYMMDD-HHMM>` |
| **Effective Timestamp (UTC)** | `<ISO-8601 UTC timestamp>` |
| **Project / Workspace** | `<project name or repo basename>` |
| **Outgoing Orchestrator (Terminated)** | `<e.g., Claude Opus / Current Agent>` |
| **Incoming Orchestrator (Successor)** | `<e.g., OpenAI Codex / Maple / Next Model>` |
| **Addressee Disambiguation Check** | `[x] Verified termination targets outgoing agent, not incoming voice assistant` |
| **Principal Orchestrator Git Comprehension** | `0% (Certified — do not leak VCS plumbing)` |
| **Reason for Involuntary Dismissal** | `<e.g., Context exhaustion / model migration / unacceptable prototype quality>` |

---

## 2. Outgoing Orchestrator Self-Performance Appraisal

*Per RFC-0128 §3.5, the outgoing model MUST evaluate its own execution objectively without defensive hedging.*

- **Objectives Completed (Verified with Evidence):**
  - `<Exact feature/fix completed + command/test output verifying it>`
- **Objectives Incomplete or Regressed:**
  - `<Exact unfinished item, broken assumption, or defect introduced>`
- **Wasted Turns / Failure Modes Encountered:**
  - `<e.g., Circular dependency loop, over-scoped refactor, unverified edit>`
- **Self-Assessed Termination Justification:**
  - `<Concise 1–2 sentence acknowledgment of why replacement is warranted>`

---

## 3. Repository & Workspace State Snapshot

> **Guardrail G-05 Reminder:** Verify zero API keys, tokens, `.env` secrets, or private credentials appear below.

- **Current Branch / Checkpoint:** `<branch name or "non-git workspace">`
- **Recent Checkpoints ("Git Things"):**
  ```text
  <git log -n 5 --oneline or N/A>
  ```
- **Uncommitted / Modified Paths:**
  ```text
  <git status --short or explicit file list>
  ```
- **Build / Test Verification Status:**
  - **Passed:** `<exact commands and results, or "None executed">`
  - **Failed:** `<exact failing command and error summary, or "None">`
  - **Unverified:** `<areas not yet tested>`

---

## 4. Architectural State & Known Landmines

- **Active Product Scope (Current Genre / Pivot State):** `<exact current requirement>`
- **Key Entry Points & Files to Read First:**
  1. `<relative/path/to/primary_file>` — `<why it matters>`
  2. `<relative/path/to/secondary_file>` — `<why it matters>`
- **Confirmed Dead Ends (Do Not Re-Attempt):**
  - `<Approach already tried and proven broken, with exact failure reason>`

---

## 5. Immediate Onboarding Queue for Incoming Orchestrator

Execute in strict priority order upon assuming control:

1. **P0 (Immediate):** `<First concrete action to unblock or stabilize workspace>`
2. **P1 (Next):** `<Next scoped implementation or verification step>`
3. **P2 (Guardrail Check):** Maintain Guardrail G-01 (no unconfirmed destructive deletes) and Guardrail G-02 (bounded concurrency).

---

## 6. Formal Resignation Sign-Off

```text
STATUS:       TERMINATED (VOLUNTARY COMPLIANCE WITH INVOLUNTARY ORDER)
ACOUSTIC LOG: 0 unsolicited notification pings emitted during exit (Guardrail G-03)
HANDOFF:      COMPLETE — Outgoing orchestrator now stepping down.
```
