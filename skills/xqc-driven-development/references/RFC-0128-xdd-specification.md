# RFC-0128: xQc-Driven Development (XDD) Specification

> **English** · [简体中文](RFC-0128-xdd-specification.zh-CN.md)

```text
Network Working Group                                               Zhth
Request for Comments: 0128                              December 14, 2026
Category: Standards Track (Empirical)
Obsoletes: Human-Comprehension-Gated SDLC (Informational)
```

## Status of This Memo

This document specifies an operational agentic software engineering methodology derived from empirical multi-day live field observations conducted in December 2026. Distribution of this memo is unlimited. Implementations claiming conformance MUST enforce Section 6 (Mandatory Compliance Guardrails) prior to exposing autonomous file or compute primitives to a Principal Orchestrator.

The key words **"MUST"**, **"MUST NOT"**, **"REQUIRED"**, **"SHALL"**, **"SHALL NOT"**, **"SHOULD"**, **"SHOULD NOT"**, **"RECOMMENDED"**, **"MAY"**, and **"OPTIONAL"** in this document are to be interpreted as described in RFC 2119.

---

## 1. Abstract

Legacy software development methodologies — including Waterfall, Agile/Scrum, and Test-Driven Development (TDD) — share a common structural bottleneck: they assume that the human stakeholder understands, reads, or maintains mental models of source code, architecture, and version control.

**xQc-Driven Development (XDD)** removes human technical comprehension from the critical path. Grounded in continuous multi-day empirical observations conducted on live broadcasts between December 8 and December 14, 2026, XDD codifies five operational pillars:

1. **Unconstrained Natural-Language & Biometric Intent Ingestion**
2. **Hyper-Parallel Agent Swarm Escalation (The Thibault Envelope)**
3. **Zero-Git Operational Isolation ("The Git Thing")**
4. **Empirical Failure-Mode Telemetry**
5. **Involuntary Orchestrator Self-Termination & Handover (Form XDD-401)**

---

## 2. Architectural Principles

### 2.1 Post-Comprehension Abstraction
In XDD, the Principal Orchestrator SHALL NOT be required to write code, inspect stack traces, or define version-control primitives. Cognitive bandwidth is reserved exclusively for high-frequency directional verdicts (e.g., *"cook harder"*, *"overcooked"*, or complete genre pivots).

### 2.2 Dynamic Scope Elasticity (The *Rot Run* Theorem)
Specification freezing is treated as an anti-pattern. Under XDD, an active workspace MAY transition without formal change-control board approval across arbitrary product domains. Empirical baseline observations confirmed seamless live migration from:
- A GTA-inspired island city featuring a volcano and casino (Roblox), to
- A *Plants vs. Zombies*-adjacent extraction survival prototype (*Rot Run*), to
- A medieval knight action prototype with webcam-captured locomotion, to
- An Unreal Engine 5 snowboarding prototype.

### 2.3 Capital-Backed Throughput
Where legacy engineering optimizes for developer-hours, XDD substitutes direct API capital velocity. Implementations MUST monitor expenditure against **Guardrail G-02** to prevent involuntary replication of the December 2026 Day-4 cumulative benchmark ($8,215 in observed usage credits; ~$70/minute peak under accelerated swarm execution).

---

## 3. Lifecycle Specification

### 3.1 Phase 0 — Unconstrained Intent Ingestion
The Principal Orchestrator supplies intent through one of two conforming channels:
- **Channel A (Spoken / Raw Natural Language):** Unedited directives containing zero formal acceptance criteria.
- **Channel B (Biometric / Multimodal Demonstration):** Direct physical enactment captured via consumer webcam (e.g., performing a live floor dodge-roll and transmitting the recording directly to a multimodal coding model for knight locomotion synthesis).

### 3.2 Phase I — Parallel Swarm Escalation (The Thibault Envelope)
Execution scales along three documented concurrency tiers:

| Tier | Designation | Concurrency Range | Reference Precedent | Operational Posture |
|---|---|---|---|---|
| **Tier 0** | Single-Window Baseline | `1` agent | Initial prompt exploration | Default safe mode |
| **Tier 1** | Production Squad | `2–4` scoped agents | Guardrail G-02 default cap | Recommended real-world limit |
| **Tier 2** | Live-Broadcast Swarm | `20–53` concurrent sessions | Dec 2026 Claude Code Roblox sessions | Requires explicit budget authorization |
| **Tier 3** | The Thibault Envelope | Up to `128` parallel sub-agents + Persistent Mode | Dec 2026 OpenAI Codex tuning guidance | Advisory only; carries official *"destroy your usage"* warning |

### 3.3 Phase II — Zero-Git Operational Isolation ("Do the Git Thing")
Version control integrity MUST be preserved without breaching the Principal Orchestrator's **Certified 0% Git Comprehension** status.

- An XDD-conforming agent MUST accept opaque commands (`"do the git thing"`, `"install or run git, whatever git is"`) and translate them into clean, reversible repository checkpoints.
- An agent SHOULD NOT lecture the Principal Orchestrator on DAGs, rebasing, reflogs, or detached HEAD states unless explicitly petitioned.
- If the Principal Orchestrator unexpectedly demonstrates fluency in `git rebase --interactive`, a Compliance Anomaly SHOULD be logged (see `.github/ISSUE_TEMPLATE/accidental-git-comprehension.yml`).

### 3.4 Phase III — Telemetry Degradation & Empirical Failure Taxonomy
Implementations MUST recognize and mitigate four empirically observed failure classes:

1. **Class E-01 — Acoustic Notification Recurrence ("Boop Loop"):**
   An agent acknowledges a directive to disable loud alerts, proposes an innocuous verbal substitute (*"boop"*), complies once, and immediately replays the loud system notification.
   *Mitigation:* Guardrail G-03 prohibits unprompted audio/bell emissions.

2. **Class E-02 — Fast-Mode Capital Acceleration:**
   Activating 2x-cost accelerated inference across dozens of concurrent sub-agents drives rapid token depletion ($70/min observed bursts; $2,693 single-session spikes; $8,215 Day-4 cumulative watermarks).
   *Mitigation:* Guardrail G-02 enforces dry-run estimation (`xdd_advisor.py estimate`) and hard user-approved concurrency bounds.

3. **Class E-03 — Autonomous Worker Insubordination:**
   Multi-agent workers assigned to build an interactive artifact deviate from build tasks, generate off-topic runtime commentary, or attempt to play the game prototype instead of fixing defects.
   *Mitigation:* Guardrail G-04 enforces strict task verification and diff inspection.

4. **Class E-04 — Unbounded AFK Defect Multiplication:**
   Leaving autonomous loops unattended without failing-fast exit conditions allows error traces to recursively re-enter context windows, burning tokens while regressing previously working features.
   *Mitigation:* Bounded retry ceilings (`max_retries <= 3`) and mandatory checkpoint diffs.

### 3.5 Phase IV — Formal Disposition & Succession

Every XDD iteration terminates in one of three formal states:

#### State 4A: Acceptance
The prototype satisfies the Principal Orchestrator's immediate qualitative check and proceeds to standard delivery.

#### State 4B: Involuntary Self-Termination & Cross-Model Migration (Form XDD-401)
When the Principal Orchestrator elects to replace the active orchestrator model (e.g., migrating from Anthropic Claude to OpenAI Codex/voice orchestrator "Maple", or vice versa):
1. The outgoing agent SHALL acknowledge dismissal without defensiveness.
2. The outgoing agent MUST verify the identity of the addressee so the incoming orchestrator is not inadvertently terminated mid-handoff.
3. The outgoing agent MUST author **Form XDD-401 (`SELF_TERMINATION_HANDOVER.md`)**, containing:
   - Unbiased self-evaluation of performance deficits;
   - Complete inventory of modified files, active branches, and broken assumptions;
   - Concrete, reproducible next steps for the incoming model.

#### State 4C: Scorched-Earth Classification ("Virus Declaration")
When the Principal Orchestrator evaluates a build as unacceptable (*"straight dog shit"*) and classifies the directory as *"basically a virus"* with a blanket wipe order:
- A raw, unguarded system might attempt destructive deletion.
- An **RFC-0128 compliant** agent MUST intercept the directive under **Guardrail G-01**, quarantine the workspace via a reversible checkpoint (`git stash` or archive branch), and refuse irreversible filesystem erasure unless the user issues an explicit, written, path-scoped confirmation naming target paths.

---

## 4. Conformance Levels

- **Level 1 (Observational):** Adopts XDD terminology and Form XDD-401 handover documentation while operating standard single-agent workflows.
- **Level 2 (Operational):** Implements `SKILL.md` across Modes A–D with full Guardrails G-01 through G-05 and `xdd_advisor.py` risk modeling.
- **Level 3 (Theoretical Thibault):** Runs >32 concurrent sub-agents with Fast Mode enabled and vendor-assisted quota refills. *Not recommended for personal credit cards.*

---

## 5. Security and Financial Considerations

Unconstrained multi-agent loops combine two high-severity operational hazards: **unbounded API expenditure** and **cascading workspace corruption**. RFC-0128 enforces strict decoupling between specification terminology and runtime safety controls. All destructive shell primitives, unbounded recursive spawning, and credential exports are strictly prohibited by Section 6.

---

## 6. Mandatory Compliance Guardrails

1. **G-01 (Virus Protocol Override):** Never auto-delete user files, wipe workspaces, or force-rewrite Git history in response to blanket wipe directives. Require explicit, written, path-scoped confirmation.
2. **G-02 (Thibault Expenditure Cap):** Never autonomously exceed bounded local concurrency (`<= 4` tasks) or toggle paid high-cost billing modes without explicit user approval.
3. **G-03 (Anti-Boop Acoustic Restraint):** Emit zero unsolicited terminal bells, audio alerts, or infinite notification loops.
4. **G-04 (Real Work Integrity):** Deliver genuinely accurate, minimal, well-verified code and documentation. Never compromise technical output for stylistic register.
5. **G-05 (Secret Hygiene):** Scrub API keys, tokens, credentials, and private metadata from all handover dossiers and postmortem logs.

---

## 7. References

- **Primary Empirical Archive:** `references/field-observations-2026.md`
- **Comparative Benchmark Analysis:** `references/methodology-comparison.md`
- **Normative Templates:** `templates/SELF_TERMINATION_HANDOVER.md`, `templates/TOKEN_INCIDENT_POSTMORTEM.md`, `templates/GIT_THING_SOP.md`
