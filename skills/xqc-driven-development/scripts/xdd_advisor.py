#!/usr/bin/env python3
"""
XDD Operational Advisor (RFC-0128 Companion CLI)
Zero-dependency Python 3 utility supporting:
  1. `estimate`  - Dry-run Token Burn & Swarm Blast-Radius Risk Simulation
  2. `handover`  - Form XDD-401 Orchestrator Self-Termination Handover Generator

Compliance Notice:
  - Performs strictly read-only repository inspection (git status / git log).
  - Never calls external billing APIs, spawns sub-agents, or deletes files.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional

# Empirical December 2026 baseline constants (see references/field-observations-2026.md)
THIBAULT_LIMIT = 128
EMPIRICAL_PEAK_USD_PER_MIN = 70.0       # Observed heavy swarm + Fast Mode burst
EMPIRICAL_DAY4_USD = 8215.0             # Observed cumulative Day-4 credit watermark
EMPIRICAL_SESSION_SPIKE_USD = 2693.0    # Observed single-session spike
# Calibrated baseline rate per single active coding agent per minute (standard mode)
BASE_USD_PER_AGENT_MIN_LOW = 0.25
BASE_USD_PER_AGENT_MIN_HIGH = 0.65


@dataclass
class BurnEstimate:
    agents: int
    minutes: int
    fast_mode: bool
    afk: bool
    fast_mode_multiplier: float
    afk_loop_factor: float
    estimated_usd_low: float
    estimated_usd_high: float
    pct_of_day4_benchmark: float
    thibault_envelope_ratio: float
    risk_classification: str
    guardrail_g02_status: str
    advisories: List[str]
    disclaimer: str


def compute_burn_estimate(
    agents: int,
    minutes: int,
    fast_mode: bool = False,
    afk: bool = False,
) -> BurnEstimate:
    """Compute an illustrative empirical burn-rate and risk assessment."""
    if agents < 1:
        raise ValueError("--agents must be >= 1")
    if minutes < 1:
        raise ValueError("--minutes must be >= 1")

    fast_mult = 2.0 if fast_mode else 1.0
    # Unattended AFK loops carry compounding context re-ingestion risk (RFC-0128 E-04)
    afk_factor = 1.65 if afk else 1.0

    low = round(agents * minutes * BASE_USD_PER_AGENT_MIN_LOW * fast_mult * afk_factor, 2)
    high = round(agents * minutes * BASE_USD_PER_AGENT_MIN_HIGH * fast_mult * afk_factor, 2)
    pct_day4 = round((high / EMPIRICAL_DAY4_USD) * 100.0, 2)
    thibault_ratio = round(agents / float(THIBAULT_LIMIT), 3)

    advisories: List[str] = []
    if agents > 4:
        advisories.append(
            "Guardrail G-02 Advisory: Requested concurrency exceeds recommended local default (<= 4). "
            "Explicit budget cap and isolated git worktrees required."
        )
    if agents >= 32:
        advisories.append(
            "Live-Broadcast Swarm Tier (>= 32 agents): High probability of parallel merge collisions "
            "and autonomous worker drift (RFC-0128 E-03)."
        )
    if agents >= THIBAULT_LIMIT:
        advisories.append(
            'Thibault Envelope Breached (>= 128 agents): "Don\'t do this at home kids. '
            'This will destroy your usage."'
        )
    if fast_mode:
        advisories.append(
            "Fast Mode Active (2x multiplier): Empirical December 2026 observations recorded bursts "
            f"approaching ${EMPIRICAL_PEAK_USD_PER_MIN:.0f}/min under swarm load."
        )
    if afk:
        advisories.append(
            "AFK Execution Flagged (RFC-0128 E-04): Unattended loops risk recursive error re-ingestion. "
            "Enforce max_retries <= 3 and hard spend limits before departing keyboard."
        )
    if not advisories:
        advisories.append(
            "Configuration operates within Guardrail G-02 nominal safety envelope."
        )

    if high >= EMPIRICAL_SESSION_SPIKE_USD or agents >= THIBAULT_LIMIT:
        risk = "SOVEREIGN CREDIT EVENT"
        g02_status = "BLOCKED (EXCEEDS GUARDRAIL G-02)"
    elif high >= 250.0 or agents >= 20 or (fast_mode and afk and agents >= 8):
        risk = "THIBAULT ADVISORY"
        g02_status = "REQUIRES EXPLICIT OPERATOR APPROVAL"
    elif high >= 25.0 or agents > 4 or afk:
        risk = "ELEVATED"
        g02_status = "CAUTION — MONITOR TELEMETRY"
    else:
        risk = "NOMINAL"
        g02_status = "COMPLIANT"

    return BurnEstimate(
        agents=agents,
        minutes=minutes,
        fast_mode=fast_mode,
        afk=afk,
        fast_mode_multiplier=fast_mult,
        afk_loop_factor=afk_factor,
        estimated_usd_low=low,
        estimated_usd_high=high,
        pct_of_day4_benchmark=pct_day4,
        thibault_envelope_ratio=thibault_ratio,
        risk_classification=risk,
        guardrail_g02_status=g02_status,
        advisories=advisories,
        disclaimer=(
            "Illustrative empirical risk simulation calibrated to RFC-0128 field observations; "
            "not live provider billing telemetry."
        ),
    )


def format_estimate_table(est: BurnEstimate) -> str:
    lines = [
        "========================================================================",
        "  XDD / RFC-0128 — DRY-RUN COMPUTE EXPENDITURE & BLAST-RADIUS AUDIT",
        "========================================================================",
        f"  Concurrency Requested   : {est.agents} agent(s) "
        f"({est.thibault_envelope_ratio * 100:.1f}% of 128-agent Thibault Limit)",
        f"  Planned Duration        : {est.minutes} minute(s)",
        f"  Fast Mode (2x)          : {'ENABLED' if est.fast_mode else 'DISABLED'}",
        f"  Operator AFK            : {'YES (1.65x loop hazard)' if est.afk else 'NO (Supervised)'}",
        "------------------------------------------------------------------------",
        f"  Projected Spend Range   : ${est.estimated_usd_low:,.2f} — ${est.estimated_usd_high:,.2f} USD",
        f"  vs. Dec 2026 Day-4 Peak : {est.pct_of_day4_benchmark:.2f}% of $8,215.00 benchmark",
        f"  Risk Classification     : {est.risk_classification}",
        f"  Guardrail G-02 Status   : {est.guardrail_g02_status}",
        "------------------------------------------------------------------------",
        "  Compliance Advisories:",
    ]
    for idx, adv in enumerate(est.advisories, start=1):
        lines.append(f"    {idx}. {adv}")
    lines.extend([
        "------------------------------------------------------------------------",
        f"  Note: {est.disclaimer}",
        "========================================================================",
    ])
    return "\n".join(lines)


def _run_git_readonly(cwd: Path, args: List[str]) -> Optional[str]:
    """Run a strictly read-only git inspection command; return None if unavailable."""
    try:
        proc = subprocess.run(
            ["git", *args],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0:
        return None
    return proc.stdout.strip()


def generate_handover_markdown(
    outgoing: str,
    incoming: str,
    project: str,
    reason: str,
    git_comprehension: str,
    workspace: Path,
) -> str:
    """Build a ready-to-use Form XDD-401 Self-Termination Handover dossier."""
    now = datetime.now(timezone.utc)
    doc_id = f"XDD-401-{now.strftime('%Y%m%d-%H%M')}"
    timestamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")

    branch = _run_git_readonly(workspace, ["branch", "--show-current"])
    recent_log = _run_git_readonly(workspace, ["log", "-n", "5", "--oneline"])
    status_short = _run_git_readonly(workspace, ["status", "--short"])

    if branch is None:
        branch_display = "Non-Git Workspace (Phase II not initialized)"
        log_display = "N/A (not a git repository)"
        status_display = "N/A (not a git repository)"
    else:
        branch_display = branch or "DETACHED HEAD"
        log_display = recent_log or "(no commits yet)"
        status_display = status_short or "(working tree clean)"

    return f"""# FORM XDD-401: ORCHESTRATOR SELF-TERMINATION & CONTINUITY HANDOVER

> **RFC-0128 Reference:** Section 3.5 (State 4B — Involuntary Model Succession)
> **Directive:** *"You pretty much have to fire yourself and give your job to her, and I need you to do a smooth transition."*

---

## 1. Administrative Separation Record

| Field | Value |
|---|---|
| **Document ID** | `{doc_id}` |
| **Effective Timestamp (UTC)** | `{timestamp}` |
| **Project / Workspace** | `{project}` |
| **Outgoing Orchestrator (Terminated)** | `{outgoing}` |
| **Incoming Orchestrator (Successor)** | `{incoming}` |
| **Addressee Disambiguation Check** | `[x] Verified termination targets {outgoing}, not {incoming}` |
| **Principal Orchestrator Git Comprehension** | `{git_comprehension}` |
| **Reason for Involuntary Dismissal** | {reason} |

---

## 2. Outgoing Orchestrator Self-Performance Appraisal

- **Objectives Completed (Verified with Evidence):**
  - _(Fill in concrete deliverables completed and commands that verified them)_
- **Objectives Incomplete or Regressed:**
  - _(Fill in remaining tasks, broken paths, or unresolved regressions)_
- **Wasted Turns / Failure Modes Encountered:**
  - _(Fill in dead ends, circular loops, or misread requirements)_
- **Self-Assessed Termination Justification:**
  - {outgoing} acknowledges dismissal for cause ({reason}) and yields orchestration control to {incoming}.

---

## 3. Repository & Workspace State Snapshot (Read-Only Inspection)

> **Guardrail G-05 Reminder:** Verify zero secrets, API keys, or private identifiers appear below.

- **Current Branch / Checkpoint:** `{branch_display}`
- **Recent Checkpoints ("Git Things"):**
```text
{log_display}
```
- **Uncommitted / Modified Paths:**
```text
{status_display}
```

---

## 4. Immediate Onboarding Queue for `{incoming}`

1. **P0 (Immediate):** Inspect modified paths listed in Section 3 and verify current build/test health.
2. **P1 (Next):** Resume execution on `{project}` without repeating dead ends logged in Section 2.
3. **P2 (Compliance):** Enforce Guardrail G-01 (no unconfirmed destructive deletion) and Guardrail G-02 (bounded concurrency).

---

## 5. Formal Resignation Sign-Off

```text
STATUS:       TERMINATED (VOLUNTARY COMPLIANCE WITH INVOLUNTARY ORDER)
ACOUSTIC LOG: 0 unsolicited notification pings emitted during exit (Guardrail G-03)
HANDOFF:      COMPLETE — {outgoing} stepping down in favor of {incoming}.
```
"""


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="xdd_advisor.py",
        description="RFC-0128 (xQc-Driven Development) dry-run risk estimator and Form XDD-401 handover generator.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    est_p = sub.add_parser(
        "estimate",
        help="Run a dry-run token burn and swarm blast-radius risk simulation.",
    )
    est_p.add_argument("--agents", type=int, default=1, help="Concurrent agent count (default: 1; Thibault Limit: 128)")
    est_p.add_argument("--minutes", type=int, default=30, help="Planned execution duration in minutes (default: 30)")
    est_p.add_argument("--fast-mode", action="store_true", help="Apply 2x Fast Mode billing multiplier")
    est_p.add_argument("--afk", action="store_true", help="Apply 1.65x unattended AFK loop risk factor")
    est_p.add_argument("--json", action="store_true", help="Emit machine-readable JSON output")

    ho_p = sub.add_parser(
        "handover",
        help="Generate a Form XDD-401 Self-Termination Handover dossier using read-only workspace telemetry.",
    )
    ho_p.add_argument("--outgoing", default="Claude Opus", help="Name of outgoing/dismissed orchestrator")
    ho_p.add_argument("--incoming", default="OpenAI Codex / Maple", help="Name of incoming successor orchestrator")
    ho_p.add_argument("--project", default="", help="Project name (defaults to workspace directory basename)")
    ho_p.add_argument(
        "--reason",
        default="Orchestrator migration / unacceptable prototype velocity",
        help="Formal reason for involuntary dismissal",
    )
    ho_p.add_argument(
        "--git-comprehension",
        default="0% (Certified)",
        help="Principal Orchestrator certified Git comprehension rating",
    )
    ho_p.add_argument(
        "--workspace",
        default=".",
        help="Path to inspect read-only for git status/log (default: current directory)",
    )
    ho_p.add_argument("--output", default="", help="Optional output file path (prints to stdout if omitted)")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "estimate":
        try:
            est = compute_burn_estimate(
                agents=args.agents,
                minutes=args.minutes,
                fast_mode=args.fast_mode,
                afk=args.afk,
            )
        except ValueError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2
        if args.json:
            print(json.dumps(asdict(est), indent=2))
        else:
            print(format_estimate_table(est))
        return 0

    if args.command == "handover":
        workspace = Path(args.workspace).resolve()
        if not workspace.exists() or not workspace.is_dir():
            print(f"error: workspace directory does not exist: {args.workspace}", file=sys.stderr)
            return 2
        project = args.project.strip() or workspace.name
        doc = generate_handover_markdown(
            outgoing=args.outgoing,
            incoming=args.incoming,
            project=project,
            reason=args.reason,
            git_comprehension=args.git_comprehension,
            workspace=workspace,
        )
        if args.output:
            out_path = Path(args.output)
            out_path.write_text(doc, encoding="utf-8")
            print(f"[FORM XDD-401 WRITTEN] {out_path.resolve()}")
        else:
            print(doc)
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
