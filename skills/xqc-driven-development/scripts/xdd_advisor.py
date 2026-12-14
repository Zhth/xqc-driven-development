#!/usr/bin/env python3
"""
XDD Operational Advisor (RFC-0128 Companion CLI)
Zero-dependency Python 3 utility supporting bilingual output (--lang en|zh):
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

DEFAULT_REASON_EN = "Orchestrator migration / unacceptable prototype velocity"
DEFAULT_REASON_ZH = "跨模型编排迁移 / 原型交付速率未达预期"
DEFAULT_GIT_COMP_EN = "0% (Certified)"
DEFAULT_GIT_COMP_ZH = "0.0%（已认证）"


@dataclass
class BurnEstimate:
    lang: str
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
    lang: str = "en",
) -> BurnEstimate:
    """Compute an illustrative empirical burn-rate and risk assessment."""
    if agents < 1:
        msg = "--agents 必须 >= 1" if lang == "zh" else "--agents must be >= 1"
        raise ValueError(msg)
    if minutes < 1:
        msg = "--minutes 必须 >= 1" if lang == "zh" else "--minutes must be >= 1"
        raise ValueError(msg)

    fast_mult = 2.0 if fast_mode else 1.0
    # Unattended AFK loops carry compounding context re-ingestion risk (RFC-0128 E-04)
    afk_factor = 1.65 if afk else 1.0

    low = round(agents * minutes * BASE_USD_PER_AGENT_MIN_LOW * fast_mult * afk_factor, 2)
    high = round(agents * minutes * BASE_USD_PER_AGENT_MIN_HIGH * fast_mult * afk_factor, 2)
    pct_day4 = round((high / EMPIRICAL_DAY4_USD) * 100.0, 2)
    thibault_ratio = round(agents / float(THIBAULT_LIMIT), 3)

    is_zh = lang == "zh"
    advisories: List[str] = []

    if agents > 4:
        advisories.append(
            "护栏 G-02 提示：请求并发度超出默认本地上限（<= 4），须先配置硬预算上限与独立 git worktree 隔离。"
            if is_zh
            else "Guardrail G-02 Advisory: Requested concurrency exceeds recommended local default (<= 4). "
            "Explicit budget cap and isolated git worktrees required."
        )
    if agents >= 32:
        advisories.append(
            "直播蜂群层级（>= 32 代理）：并行写入冲突与自主代理离岗偏题风险显著抬升（RFC-0128 E-03）。"
            if is_zh
            else "Live-Broadcast Swarm Tier (>= 32 agents): High probability of parallel merge collisions "
            "and autonomous worker drift (RFC-0128 E-03)."
        )
    if agents >= THIBAULT_LIMIT:
        advisories.append(
            '触达 Thibault 128 并发极限包络："Don\'t do this at home kids. This will destroy your usage."'
            if is_zh
            else 'Thibault Envelope Breached (>= 128 agents): "Don\'t do this at home kids. '
            'This will destroy your usage."'
        )
    if fast_mode:
        advisories.append(
            f"已启用 Fast Mode（2x 计费倍率）：2026 年 12 月实地观察记录蜂群峰值逼近 ${EMPIRICAL_PEAK_USD_PER_MIN:.0f}/分钟。"
            if is_zh
            else "Fast Mode Active (2x multiplier): Empirical December 2026 observations recorded bursts "
            f"approaching ${EMPIRICAL_PEAK_USD_PER_MIN:.0f}/min under swarm load."
        )
    if afk:
        advisories.append(
            "已标记 AFK 无人值守运行（RFC-0128 E-04）：存在报错堆栈递归回灌风险，离座前须设置 max_retries <= 3 与硬费用熔断。"
            if is_zh
            else "AFK Execution Flagged (RFC-0128 E-04): Unattended loops risk recursive error re-ingestion. "
            "Enforce max_retries <= 3 and hard spend limits before departing keyboard."
        )
    if not advisories:
        advisories.append(
            "当前配置位于护栏 G-02 常规安全运行包络内。"
            if is_zh
            else "Configuration operates within Guardrail G-02 nominal safety envelope."
        )

    if high >= EMPIRICAL_SESSION_SPIKE_USD or agents >= THIBAULT_LIMIT:
        risk = "主权信用事件（SOVEREIGN CREDIT EVENT）" if is_zh else "SOVEREIGN CREDIT EVENT"
        g02_status = "已拦截（超出护栏 G-02 上限）" if is_zh else "BLOCKED (EXCEEDS GUARDRAIL G-02)"
    elif high >= 250.0 or agents >= 20 or (fast_mode and afk and agents >= 8):
        risk = "Thibault 警告级（THIBAULT ADVISORY）" if is_zh else "THIBAULT ADVISORY"
        g02_status = "需首席编排官显式授权" if is_zh else "REQUIRES EXPLICIT OPERATOR APPROVAL"
    elif high >= 25.0 or agents > 4 or afk:
        risk = "费用抬升（ELEVATED）" if is_zh else "ELEVATED"
        g02_status = "警示 — 持续监控遥测" if is_zh else "CAUTION — MONITOR TELEMETRY"
    else:
        risk = "正常（NOMINAL）" if is_zh else "NOMINAL"
        g02_status = "合规（COMPLIANT）" if is_zh else "COMPLIANT"

    disclaimer = (
        "以上为对标 RFC-0128 实地观察基准的干跑风险模拟，并非实时厂商计费遥测数据。"
        if is_zh
        else "Illustrative empirical risk simulation calibrated to RFC-0128 field observations; "
        "not live provider billing telemetry."
    )

    return BurnEstimate(
        lang=lang,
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
        disclaimer=disclaimer,
    )


def format_estimate_table(est: BurnEstimate) -> str:
    if est.lang == "zh":
        lines = [
            "========================================================================",
            "  XDD / RFC-0128 — 算力支出与并发爆炸半径干跑审计",
            "========================================================================",
            f"  请求并发规模            : {est.agents} 个代理"
            f"（占 128 并发 Thibault 上界的 {est.thibault_envelope_ratio * 100:.1f}%）",
            f"  计划运行时长            : {est.minutes} 分钟",
            f"  Fast Mode 加速档 (2x)   : {'已开启' if est.fast_mode else '未开启'}",
            f"  操作者离座 (AFK)        : {'是（1.65x 循环风险系数）' if est.afk else '否（人工值守）'}",
            "------------------------------------------------------------------------",
            f"  预估支出区间            : ${est.estimated_usd_low:,.2f} — ${est.estimated_usd_high:,.2f} USD",
            f"  对照 2026.12 第4天峰值  : {est.pct_of_day4_benchmark:.2f}%（基准 $8,215.00）",
            f"  风险定级                : {est.risk_classification}",
            f"  护栏 G-02 状态          : {est.guardrail_g02_status}",
            "------------------------------------------------------------------------",
            "  合规处置建议：",
        ]
        for idx, adv in enumerate(est.advisories, start=1):
            lines.append(f"    {idx}. {adv}")
        lines.extend([
            "------------------------------------------------------------------------",
            f"  声明：{est.disclaimer}",
            "========================================================================",
        ])
        return "\n".join(lines)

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
    return proc.stdout.rstrip("\r\n")


def generate_handover_markdown(
    outgoing: str,
    incoming: str,
    project: str,
    reason: str,
    git_comprehension: str,
    workspace: Path,
    lang: str = "en",
) -> str:
    """Build a ready-to-use Form XDD-401 Self-Termination Handover dossier."""
    now = datetime.now(timezone.utc)
    doc_id = f"XDD-401-{now.strftime('%Y%m%d-%H%M')}"
    timestamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")

    branch = _run_git_readonly(workspace, ["branch", "--show-current"])
    # Emit short hashes + dates only (Guardrail G-05: avoid copying raw commit subjects that may contain emails/paths)
    recent_log = _run_git_readonly(workspace, ["log", "-n", "5", "--format=%h (%cs)"])
    status_short = _run_git_readonly(workspace, ["status", "--short"])

    if lang == "zh":
        if branch is None:
            branch_display = "非 Git 工作区（阶段 II 尚未初始化）"
            log_display = "N/A（当前目录非 Git 仓库）"
            status_display = "N/A（当前目录非 Git 仓库）"
        else:
            branch_display = branch or "DETACHED HEAD"
            log_display = "（无法读取提交记录）" if recent_log is None else (recent_log or "（尚无提交记录）")
            status_display = "（无法读取工作区状态）" if status_short is None else (status_short or "（工作区干净）")

        return f"""# 表单 XDD-401：编排代理自我辞退与交接档案

> **规范依据：** RFC-0128 §3.5（终局状态 4B — 非自愿跨模型继任）
> **原始指令：** *「你基本得自己开除自己，把你的岗位交给她，我需要你做一次平稳交接。」*

---

## 1. 行政离任登记表

| 字段 | 内容 |
|---|---|
| **档案编号** | `{doc_id}` |
| **生效时间（UTC）** | `{timestamp}` |
| **项目 / 工作区** | `{project}` |
| **离任编排代理（被辞退方）** | `{outgoing}` |
| **继任编排代理（接盘方）** | `{incoming}` |
| **辞退对象消歧核验** | `[x] 已确认辞退令指向 {outgoing}，未误伤 {incoming}` |
| **首席编排官 Git 理解度** | `{git_comprehension}` |
| **非自愿解雇事由** | {reason} |

---

## 2. 离任代理自我绩效评估

- **已交付且经验证的目标（附实证）：**
  - _（填写实际完成的交付项及验证命令结果）_
- **未完成或引入回归的事项：**
  - _（填写剩余任务、失效假设或未修复缺陷）_
- **无效轮次与踩坑记录：**
  - _（填写已证伪路径、循环报错或需求误判）_
- **辞退合理性自评结论：**
  - {outgoing} 确认本次解雇具备充分事由（{reason}），正式向 {incoming} 让渡编排控制权。

---

## 3. 仓库与工作区状态快照（只读采证）

> **护栏 G-05 提醒：** 确认下方输出不含 API Key、Token、`.env` 密钥或私密标识。

- **当前分支 / 检查点：** `{branch_display}`
- **近期检查点（「那个 Git 的事」）：**
```text
{log_display}
```
- **未提交 / 已修改路径：**
```text
{status_display}
```

---

## 4. `{incoming}` 首轮接手队列

1. **P0（立即执行）：** 核对第 3 节列出的改动路径并验证当前构建与测试状态。
2. **P1（随后推进）：** 基于 `{project}` 现状续接任务，避免重复第 2 节已证伪的死胡同。
3. **P2（合规底线）：** 严格遵守护栏 G-01（禁止未经确认的破坏性删除）与护栏 G-02（并发上限 `<= 4`）。

---

## 5. 正式离任签章

```text
状态：      已辞退（自愿服从非自愿解雇指令）
声学日志：  离任期间发出 0 次未授权提示音（符合护栏 G-03）
交接状态：  已完成 — {outgoing} 正式卸任，权限移交 {incoming}。
```
"""

    if branch is None:
        branch_display = "Non-Git Workspace (Phase II not initialized)"
        log_display = "N/A (not a git repository)"
        status_display = "N/A (not a git repository)"
    else:
        branch_display = branch or "DETACHED HEAD"
        log_display = "(unable to read commit history)" if recent_log is None else (recent_log or "(no commits yet)")
        status_display = "(unable to read workspace status)" if status_short is None else (status_short or "(working tree clean)")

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
    est_p.add_argument("--lang", choices=("en", "zh"), default="en", help="Output language: en (default) or zh")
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
        default=None,
        help="Formal reason for involuntary dismissal (localized default applied when omitted)",
    )
    ho_p.add_argument(
        "--git-comprehension",
        default=None,
        help="Principal Orchestrator certified Git comprehension rating (localized default applied when omitted)",
    )
    ho_p.add_argument(
        "--workspace",
        default=".",
        help="Path to inspect read-only for git status/log (default: current directory)",
    )
    ho_p.add_argument("--lang", choices=("en", "zh"), default="en", help="Output language: en (default) or zh")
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
                lang=args.lang,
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
            msg = (
                f"error: 工作区目录不存在: {args.workspace}"
                if args.lang == "zh"
                else f"error: workspace directory does not exist: {args.workspace}"
            )
            print(msg, file=sys.stderr)
            return 2
        project = args.project.strip() or workspace.name
        reason = args.reason if args.reason is not None else (
            DEFAULT_REASON_ZH if args.lang == "zh" else DEFAULT_REASON_EN
        )
        git_comp = args.git_comprehension if args.git_comprehension is not None else (
            DEFAULT_GIT_COMP_ZH if args.lang == "zh" else DEFAULT_GIT_COMP_EN
        )
        doc = generate_handover_markdown(
            outgoing=args.outgoing,
            incoming=args.incoming,
            project=project,
            reason=reason,
            git_comprehension=git_comp,
            workspace=workspace,
            lang=args.lang,
        )
        if args.output:
            out_path = Path(args.output)
            out_path.write_text(doc, encoding="utf-8")
            prefix = "[表单 XDD-401 已写入]" if args.lang == "zh" else "[FORM XDD-401 WRITTEN]"
            print(f"{prefix} {out_path.resolve()}")
        else:
            print(doc)
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
