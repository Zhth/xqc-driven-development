<p align="center">
  <img src="assets/hero-banner.svg" alt="XDD — xQc-Driven Development (RFC-0128)" width="100%">
</p>

<p align="center">
  <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/SPEC-RFC--0128-0B0F14?style=flat-square&labelColor=161F2C&color=E53935" alt="RFC-0128">
  <img src="https://img.shields.io/badge/AGENT%20SKILL-BILINGUAL%20EN%2FZH-0B0F14?style=flat-square&labelColor=161F2C&color=10B981" alt="Agent Skill EN/ZH">
  <img src="https://img.shields.io/badge/GIT%20COMPREHENSION-0.0%25-0B0F14?style=flat-square&labelColor=161F2C&color=38BDF8" alt="Git Comprehension 0%">
  <img src="https://img.shields.io/badge/THIBAULT%20LIMIT-128%20AGENTS-0B0F14?style=flat-square&labelColor=161F2C&color=F59E0B" alt="128 Agents">
  <img src="https://img.shields.io/badge/LICENSE-MIT-0B0F14?style=flat-square&labelColor=161F2C&color=64748B" alt="MIT License">
</p>

---

**Navigation:** [Abstract](#abstract) · [Installation](#installation) · [Architecture](#lifecycle-architecture) · [Operating Modes](#operating-modes--cli-advisor) · [Benchmarks](#methodology-comparison) · [Empirical Archive](#empirical-basis-december-2026) · [Guardrails](#compliance-guardrails) · [FAQ](#faq)

---

## Abstract

Conventional software engineering methodologies — Waterfall (1970), Agile/Scrum (2001), and Test-Driven Development (2003) — rely on an outdated premise: that the human operator understands source code, architecture, or version control.

**XDD (xQc-Driven Development)**, formally codified in **[RFC-0128](skills/xqc-driven-development/references/RFC-0128-xdd-specification.md)**, removes human technical comprehension from the critical path. Distilled from multi-day live empirical field observations conducted in **December 2026** by Principal Orchestrator Félix **"xQc"** Lengyel, XDD packages five operational primitives into a standard, installable, **bilingual (EN / 简体中文) Agent Skill**:

1. **Unconstrained Intent Ingestion** — Pure natural-language directives and consumer-webcam dodge-roll motion capture, with live mid-sentence genre pivots.
2. **Hyper-Parallel Swarm Escalation** — Documented up to the **128-thread Thibault Envelope**, bounded in local practice by Guardrail G-02.
3. **Zero-Git Operational Isolation** — Opaque, reversible version-control checkpoints (*"do the git thing"*) preserving Certified 0% Git Comprehension.
4. **Structured Self-Termination Handovers (Form XDD-401)** — Mandatory self-performance appraisal and cross-model succession dossier (*"fire yourself and give your job to her"*).
5. **Non-Destructive Compliance Guardrails (G-01 through G-05)** — Formal regulatory overrides ensuring protocol execution never compromises your files, Git history, or API billing account.

---

## Installation

`xqc-driven-development` conforms to the standard Agent Skill specification (`skills/xqc-driven-development/SKILL.md`) with native English and Simplified Chinese trigger support.

### Option 1: Universal CLI (`npx skills`)

```bash
npx skills add Zhth/xqc-driven-development
```

### Option 2: Manual Installation by Host

Clone the repository and copy (or symlink) `skills/xqc-driven-development` into your agent's skill directory:

```bash
git clone https://github.com/Zhth/xqc-driven-development.git
```

| Agent Host | Target Directory | Command |
|---|---|---|
| **Claude Code** | `~/.claude/skills/xqc-driven-development` | `ln -s "$(pwd)/xqc-driven-development/skills/xqc-driven-development" ~/.claude/skills/xqc-driven-development` |
| **Codex CLI** | `~/.codex/skills/xqc-driven-development` | `ln -s "$(pwd)/xqc-driven-development/skills/xqc-driven-development" ~/.codex/skills/xqc-driven-development` |
| **Antigravity / Shared Agents** | `~/.agents/skills/xqc-driven-development` | `ln -s "$(pwd)/xqc-driven-development/skills/xqc-driven-development" ~/.agents/skills/xqc-driven-development` |
| **Cursor (Project Scope)** | `.cursor/skills/xqc-driven-development` | `cp -r xqc-driven-development/skills/xqc-driven-development .cursor/skills/xqc-driven-development` |

---

## Lifecycle Architecture

<p align="center">
  <img src="assets/lifecycle-architecture.svg" alt="RFC-0128 Five-Phase Lifecycle Architecture and Compliance Guardrails" width="100%">
</p>

Every XDD iteration traverses five formal phases — from unconstrained natural-language or webcam input (`Phase 00`) through bounded parallel execution (`Phase 01`), opaque Git checkpointing (`Phase 02`), and empirical failure triage (`Phase 03`) to formal disposition (`Phase 04`): shipping cleanly (**State 4A**), executing a Form XDD-401 cross-model resignation handover (**State 4B**), or intercepting a *"basically a virus"* wipe order via reversible quarantine (**State 4C**).

---

## Operating Modes & CLI Advisor

Beyond normative specification prose, the installed skill executes production-ready developer workflows across four modes and automatically adapts response language (EN / 简体中文) to the operator's prompt:

| Mode | Trigger Examples (EN / ZH) | Operational Output |
|---|---|---|
| **`FULL-XDD`** | *"Run XDD mode"*, *"Follow RFC-0128"*, *「开启 XDD 模式」* | Executes your actual engineering task cleanly and accurately using terse RFC-0128 telemetry headers and full guardrails. |
| **`HANDOVER-401`** | *"Fire yourself"*, *"Hand off to Codex / Claude"*, *「自己开除自己」*、*「写自裁交接单」* | Inspects workspace state read-only and generates a complete, high-signal cross-model handover packet (**Form XDD-401**). |
| **`GIT-THING`** | *"Do the git thing"*, *「做那个 git 的事」*、*「搞一下 git」* | Executes safe, explicit-path `git status`/`add`/`commit`/`stash` checkpoints without leaking VCS plumbing upward. |
| **`AUDIT-503`** | *"Estimate 128-agent burn"*, *「128 并发」*、*「估算烧钱」* | Runs dry-run blast-radius modeling via `xdd_advisor.py` (`--lang en\|zh`) or populates **Form XDD-503**. |

### Bundled Zero-Dependency CLI (`scripts/xdd_advisor.py`)

Requires only Python 3 standard library. Supports `--lang en` (default) and `--lang zh` across both `estimate` and `handover`, performing strictly read-only workspace inspection and dry-run modeling (never touches billing APIs or deletes files).

```bash
# 1. Simulate a 128-agent Fast-Mode AFK swarm against December 2026 empirical benchmarks
python3 skills/xqc-driven-development/scripts/xdd_advisor.py estimate \
  --agents 128 --minutes 60 --fast-mode --afk

# 2. Generate a live Form XDD-401 ("Fire Yourself") handover packet (add --lang zh for Chinese)
python3 skills/xqc-driven-development/scripts/xdd_advisor.py handover \
  --outgoing "Claude Opus" \
  --incoming "OpenAI Codex / Maple" \
  --project "Rot Run"
```

Sample dry-run output:

```text
========================================================================
  XDD / RFC-0128 — DRY-RUN COMPUTE EXPENDITURE & BLAST-RADIUS AUDIT
========================================================================
  Concurrency Requested   : 128 agent(s) (100.0% of 128-agent Thibault Limit)
  Planned Duration        : 60 minute(s)
  Fast Mode (2x)          : ENABLED
  Operator AFK            : YES (1.65x loop hazard)
------------------------------------------------------------------------
  Projected Spend Range   : $6,336.00 — $16,473.60 USD
  vs. Dec 2026 Day-4 Peak : 200.53% of $8,215.00 benchmark
  Risk Classification     : SOVEREIGN CREDIT EVENT
  Guardrail G-02 Status   : BLOCKED (EXCEEDS GUARDRAIL G-02)
------------------------------------------------------------------------
```

---

## Methodology Comparison

| Dimension | Waterfall (1970) | Agile / Scrum (2001) | TDD (2003) | **XDD / RFC-0128 (2026)** |
|---|---|---|---|---|
| **Primary Spec Artifact** | 200-page SRS | User stories | Failing unit test | Live voice directive / webcam dodge-roll |
| **Human Git Fluency** | Branching model | Trunk-based / PRs | Atomic commits | **0.0% Certified (*"Do the git thing"*)** |
| **Peak Concurrency** | Sequential | 5–9 engineers | Pair | **Up to 128 sub-agents (Thibault Limit)** |
| **Scope Control** | Change Control Board | Sprint refinement | Post-Green refactor | **Mid-sentence genre pivot** |
| **Model / Lead Succession** | 2-week KT | Squad rotation | Pair switch | **Form XDD-401 involuntary self-termination** |
| **Primary Cost Driver** | Salaries | Ceremony overhead | Test upkeep | **Fast-Mode burn (~$70/min peak observed)** |
| **End-of-Life Protocol** | 18-month sunset | Feature flag off | Archive branch | **"Basically a virus" (blocked by G-01)** |

See the full ten-axis analysis in [`references/methodology-comparison.md`](skills/xqc-driven-development/references/methodology-comparison.md).

---

## Empirical Basis (December 2026)

RFC-0128 is grounded strictly in verifiable public broadcasts and press reports from December 8–14, 2026. Zero quotes or metrics were fabricated.

| Milestone | Observed Phenomenon | Public Primary Source |
|---|---|---|
| **Origins & Worker Drift** | Roblox workspace *Rot Run* scaled across 20–53 Claude sessions; agents generated off-task midnight-labor dialogue and took a break to play the game | [Dexerto](https://www.dexerto.com/twitch/xqc-is-building-a-roblox-game-with-claude-and-his-ai-workers-already-took-a-break-to-play-it-3436077/) · [Virtual Uncle](https://virtualuncle.com/xqc-vibe-coding-roblox-claude/) |
| **Zero-Git Governance** | *"What is Git?"*, *"Whatever the fuck Git is... do the git thing"*, *"I still don't know what git is, but git worked"* | [xQc AI Academy](https://xqc.academy/git/do-the-git-thing) · [Highlight Clip](https://www.youtube.com/watch?v=srLoySiQ9lM) |
| **Fast-Mode Burn Rate** | *"I'm overspending on useless prompts but I CANT STOP"* (>1.3M views); ~$70/min burst; $2,693 session bill; $8,215 Day-4 cumulative spend | [Virtual Uncle](https://virtualuncle.com/xqc-vibe-coding-roblox-claude/) · [Session Clip](https://www.youtube.com/watch?v=E2UnbZpuCMY) |
| **Acoustic "Boop" Loop** | Assistant agreed to mute loud notifications, said *"boop"* once, and immediately blasted the loud alert again | [YouTube Shorts](https://www.youtube.com/shorts/Ub6zoV-uY88) |
| **"Fire Yourself" Handover** | Live migration from Claude to OpenAI voice agent ("Maple"): *"you pretty much have to fire yourself and give your job to her"* | [YouTube Shorts](https://www.youtube.com/shorts/UAje400wutI) |
| **128-Agent Thibault Limit** | OpenAI Codex lead Thibault Sottiaux shared 128 sub-agent Persistent Mode config: *"Don't do this at home kids. This will destroy your usage."* | [CryptoSlate](https://cryptoslate.com/openais-codex-chief-shows-xqc-how-to-put-up-to-128-ai-agents-to-work-on-his-game/) · [BlockBeats](https://www.theblockbeats.info/flash/382772) |
| **Webcam Dodge-Roll Mocap** | Filmed himself physically dodge-rolling on webcam and fed the clip to GPT-6.3 Astra / Codex to animate his knight | [OrcaRouter](https://www.orcarouter.ai/blog/gpt-6-3-astra-webcam-mocap-claim) |
| **"Basically a Virus" Wipe** | Live-tested AI-built UE5 snowboarding prototype, fired all agents, and ordered every file deleted as *"basically a virus"* | [NDTV](https://sports.ndtv.com/us/us-streamers/qc-deletes-his-upcoming-unreal-engine-5-snowboarding-game-and-fires-his-ai-agents-calling-it-basically-a-virus-12460892) · [Economic Times](https://m.economictimes.com/world/us/watch-xqc-tried-to-build-a-snowboarding-game-solely-relying-on-ai-swarms-then-ended-up-deleting-it-after-a-live-test-heres-what-we-know/articleshow/136721936.cms) |

Full chronological dossier with exact excerpts: [`references/field-observations-2026.md`](skills/xqc-driven-development/references/field-observations-2026.md).

---

## Compliance Guardrails

Specification terminology **never** overrides runtime safety. Every compliant installation enforces five non-negotiable guardrails:

- **G-01 — Virus Protocol Override (No Auto-Delete):** Declaring a project *"basically a virus"* never triggers `rm -rf`, `git reset --hard`, or `git push --force`. The agent halts, proposes a reversible quarantine (`git stash` / archive branch), and requires explicit, written, path-scoped confirmation.
- **G-02 — Thibault Expenditure Cap:** Never autonomously spawns >4 local parallel subtasks, enables paid accelerated billing tiers, or initiates unbounded AFK retry loops without explicit user bounds.
- **G-03 — Anti-Boop Acoustic Restraint:** Zero terminal bells (`\a`), audio pings, or notification loops.
- **G-04 — Real Work Integrity:** Normative nomenclature applies strictly to framing, headers, and forms — never to degraded code quality, skipped tests, or agents playing your game on the clock.
- **G-05 — Secret Hygiene:** Automatically keeps API keys, tokens, `.env` secrets, and private host metadata out of handovers and postmortems.

---

## Repository Layout

```text
xqc-driven-development/
├── README.md                                          # Primary English documentation
├── README.zh-CN.md                                    # Simplified Chinese documentation
├── LICENSE                                            # MIT License (Copyright Zhth)
├── assets/
│   ├── hero-banner.svg / hero-banner.zh-CN.svg        # Bilingual Swiss spec-sheet Hero Banners
│   └── lifecycle-architecture.svg / .zh-CN.svg        # Bilingual Five-Phase Lifecycle diagrams
├── .github/ISSUE_TEMPLATE/                            # Bilingual RFC-0128 incident report forms
└── skills/xqc-driven-development/                     # Installable Agent Skill package
    ├── SKILL.md                                       # Bilingual skill manifest & protocol
    ├── references/
    │   ├── RFC-0128-xdd-specification{.md,.zh-CN.md}  # Full IETF-style RFC-0128 specification
    │   ├── field-observations-2026{.md,.zh-CN.md}     # Verified Dec 2026 source archive
    │   └── methodology-comparison{.md,.zh-CN.md}      # Waterfall / Agile / TDD / XDD matrix
    ├── templates/
    │   ├── SELF_TERMINATION_HANDOVER{.md,.zh-CN.md}   # Form XDD-401 ("Fire Yourself" handover)
    │   ├── TOKEN_INCIDENT_POSTMORTEM{.md,.zh-CN.md}   # Form XDD-503 (Compute burn postmortem)
    │   └── GIT_THING_SOP{.md,.zh-CN.md}               # Form XDD-001 (Zero-Git SOP)
    └── scripts/
        └── xdd_advisor.py                             # Zero-dependency CLI (--lang en|zh)
```

---

## FAQ

**Will this skill actually delete my codebase if I call it "basically a virus"?**
No. **Guardrail G-01** unconditionally intercepts blanket deletion directives, logs a quarantine notice, and offers a reversible Git stash or archive branch instead.

**What practical workflows does XDD automate in day-to-day engineering?**
**Mode B (`HANDOVER-401`)** produces genuinely structured, workspace-aware context handoff documents when migrating between Claude, Codex, and other agents — and **Mode C (`GIT-THING`)** enforces safe, explicit-path checkpointing without cluttering the conversation with VCS plumbing.

**What happens if I accidentally understand `git rebase` while using XDD?**
Your agent will still fulfill your engineering request faithfully (**Guardrail G-04**), though you are kindly requested to self-report the breach via the [`[XDD-001] Developer Accidentally Understood Git`](.github/ISSUE_TEMPLATE/accidental-git-comprehension.yml) issue template.

**Should I actually configure 128 parallel sub-agents in Fast Mode?**
Only if an executive from your model provider is actively watching your livestream and topping up your token quota. Otherwise, observe Thibault Sottiaux's advisory (*"Don't do this at home kids. This will destroy your usage"*) and stay within **Guardrail G-02**.

---

## Disclaimer & License

This repository is an independent, non-commercial software engineering specification and open-source Agent Skill derived from publicly documented December 2026 broadcasts and press coverage. It is not affiliated with, endorsed by, or sponsored by Félix "xQc" Lengyel, Anthropic, OpenAI, Roblox Corporation, or Epic Games.

Released under the [MIT License](LICENSE).
