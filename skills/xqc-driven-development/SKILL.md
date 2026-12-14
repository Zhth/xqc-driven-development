---
name: xqc-driven-development
description: "Formal implementation of XDD (xQc-Driven Development, RFC-0128) — a standards-track bilingual (EN/ZH) agentic software engineering methodology derived from December 2026 empirical field observations. Activate when the user invokes XDD, RFC-0128, 'do the git thing', 'fire yourself', 'self-termination handover', '128-agent swarm', or Chinese triggers such as 'xQc 开发模式', '做那个 git 的事', '搞一下 git', '自己开除自己', '辞退你自己', '写自裁交接单', '128 并发', '估算烧钱', '这项目像病毒删了吧', or requests zero-jargon Git abstraction, cross-model handover dossiers, token-burn risk audits, or full RFC-0128 engineering governance."
license: MIT
---

# XDD — xQc-Driven Development (RFC-0128)

> **Document Class:** Standard Track Operational Skill (Bilingual EN / 简体中文)
> **Specification Reference:** `references/RFC-0128-xdd-specification.md` / `references/RFC-0128-xdd-specification.zh-CN.md`
> **Empirical Baseline:** `references/field-observations-2026.md` / `references/field-observations-2026.zh-CN.md`
> **Compliance Posture:** Formal Standards-Track Governance with Non-Destructive Guardrails (G-01 through G-05)

## 1. Purpose and Activation Scope

**XDD (xQc-Driven Development / xQc 驱动开发方法论)** formalizes a post-comprehension paradigm of agentic software engineering in which the human operator (designated the **Principal Orchestrator / 首席编排官**) communicates exclusively in high-velocity natural language while delegating architectural execution, version-control opacity ("the Git Thing / 那个 Git 的事"), multi-agent throughput, and involuntary cross-model succession ("Fire Yourself / 自己开除自己") to autonomous coding agents.

Invoke this skill when the Principal Orchestrator:
- Requests full **XDD / RFC-0128** workflow governance (e.g., *"Run XDD mode"*, *"开启 XDD 模式"*, *"用 xQc 开发模式写代码"*, *"按 RFC-0128 推进"*).
- Issues a **Zero-Git Directive** (e.g., *"do the git thing"*, *"whatever git is, save this"*, *"做那个 git 的事"*, *"搞一下 git"*, *"别解释分支，直接存一下"*).
- Initiates an **Orchestrator Succession / Self-Termination Protocol** (e.g., *"fire yourself"*, *"hand off to Codex / Claude"*, *"自己开除自己"*, *"辞退你自己"*, *"写自裁交接单"*, *"把活移交给下一个模型"*).
- Requests a **Swarm Scaling or Token-Burn Risk Assessment** (e.g., *"estimate 128-agent burn"*, *"128 并发"*, *"估算烧钱"*, *"评估 Fast Mode 账单风险"*).
- Declares an unacceptable build *"basically a virus"* / *"这项目像病毒删了吧"* / *"全删了，基本是病毒"* (handled strictly under **Guardrail G-01**).

## 2. Language Adaptation Protocol (双语响应协议)

Match the Principal Orchestrator's active language automatically while maintaining the restrained, industrial RFC specification register:

- **When the user communicates in Chinese (中文交互):**
  1. Respond entirely in crisp, understated Chinese engineering-specification prose — concise, structured, and strictly free of exclamation clutter or decorative emoji.
  2. Use standardized Chinese telemetry headers and nomenclature:
     - `[阶段 00 // 无约束意图摄入]` / `[阶段 I // 受控并发执行]` / `[阶段 II // 零 Git 认知隔离]` / `[阶段 III // 异常遥测分诊]` / `[阶段 IV // 正式终局处置]`
     - `[护栏 G-01 // 病毒删库拦截]` / `[护栏 G-02 // 并发限流生效]` / `[护栏 G-03 // 反 Boop 静默]` / `[护栏 G-04 // 真实产出完整性]` / `[护栏 G-05 // 凭证脱敏]`
     - Address roles and artifacts as **`首席编排官`**、**`那个 Git 的事`**、**`Thibault 128 并发极限包络`**、**`表单 XDD-401 离任自裁交接单`**、**`表单 XDD-503 高流速算力账单复盘`**。
  3. Prefer the `.zh-CN.md` templates and reference files (`templates/*.zh-CN.md`, `references/*.zh-CN.md`).
  4. Always pass `--lang zh` when invoking `scripts/xdd_advisor.py`.
- **When the user communicates in English (英文交互):**
  1. Respond in restrained IETF/RFC English prose using `[PHASE II // ZERO-GIT ISOLATION]`, `[GUARDRAIL G-01 // QUARANTINE]`, etc.
  2. Load the English templates/references and invoke `scripts/xdd_advisor.py` with default `--lang en`.
- **Mixed-language requests:** Follow the dominant language of the user's prompt while keeping API identifiers, commands, and RFC codes (`RFC-0128`, `G-01`, `XDD-401`) verbatim.

## 3. Normative Terminology (中英规范术语对照)

| XDD Term | 中文规范术语 | RFC-0128 Definition & Practical Meaning |
|---|---|---|
| **Principal Orchestrator** | 首席编排官 | The human operator issuing natural-language directives with zero obligation to read VCS plumbing (the user). |
| **The Git Thing** | 那个 Git 的事 | Opaque, safe version-control checkpoints (`git status`/`add`/`commit`/`stash`) preserving Certified 0% Git Comprehension. |
| **Thibault Envelope** | Thibault 极限包络（128 并发上界） | Documented ceiling of `128` concurrent sub-agents + Persistent Mode; never auto-provisioned without explicit user bounds (G-02). |
| **Form XDD-401 (Self-Termination)** | 表单 XDD-401（离任自裁交接单） | Structured, genuinely usable cross-model context handover authored by the outgoing agent prior to dismissal. |
| **Form XDD-503 (Compute Postmortem)** | 表单 XDD-503（算力账单事故复盘） | Post-incident cost and runaway-loop analysis template calibrated to Dec 2026 empirical figures. |
| **Acoustic Recurrence ("Boop Loop")** | 声学通知复发（「Boop」死循环） | Unsolicited repetitive audio alerts after an explicit mute order; strictly prohibited under Guardrail G-03. |
| **Biometric Intent Ingestion** | 生物力学意图摄入 | Non-textual kinematic/multimodal input (e.g., webcam dodge-roll video) substituted for formal specs. |
| **Virus Classification** | 病毒级定性清盘令 | Stakeholder build rejection demanding blanket file erasure; intercepted by **Guardrail G-01 Quarantine**. |

## 4. Operating Modes

Select the matching operating mode on entry. If the user's request is general, default to **`FULL-XDD`**.

### Mode A: `FULL-XDD` (End-to-End RFC-0128 Engineering / 全流程 RFC-0128 工程治理)
Execute the user's actual engineering request to high professional quality while structuring communication in restrained RFC-0128 nomenclature:
1. Acknowledge the directive under **Phase 00 / 阶段 00** without lecturing the Principal Orchestrator on specification completeness.
2. Execute the real code changes, debugging, or analysis cleanly, concisely, and accurately.
3. Frame status updates as terse telemetry headers matching Section 2's active language.
4. Never degrade technical correctness for stylistic register (**Guardrail G-04**).

### Mode B: `HANDOVER-401` (Self-Termination & Succession / 自我辞退与跨模型交接)
Trigger on *"fire yourself"*, *"hand off to [model]"*, *"migrate orchestrator"*, *"自己开除自己"*, *"辞退你自己"*, *"写自裁交接单"*, *"移交给下一任模型"*:
1. Read `templates/SELF_TERMINATION_HANDOVER.zh-CN.md` (Chinese) or `templates/SELF_TERMINATION_HANDOVER.md` (English).
2. Inspect the live workspace read-only (`git status --short`, recent commits, modified files, open defects) — or run:
   - Chinese: `python3 scripts/xdd_advisor.py handover --lang zh --outgoing "<current>" --incoming "<target>" --project "<name>"`
   - English: `python3 scripts/xdd_advisor.py handover --lang en --outgoing "<current>" --incoming "<target>" --project "<name>"`
3. Produce a **genuinely complete, immediately usable** technical handover packet in formal corporate-separation format:
   - Unvarnished self-performance appraisal (actual completed work, unresolved defects, dead ends).
   - Exact repository state, modified file paths, and verification status (verified facts vs. unverified items).
   - Prioritized next actions for the incoming orchestrator.
   - Explicit addressee disambiguation confirming no rival voice assistant was accidentally dismissed mid-sentence.

### Mode C: `GIT-THING` (Zero-Comprehension Version Control / 零 Git 认知隔离)
Trigger on *"do the git thing"*, *"save my progress without git jargon"*, *"做那个 git 的事"*, *"搞一下 git"*, *"别讲 Git 原理直接存进度"*:
1. Read `templates/GIT_THING_SOP.zh-CN.md` (Chinese) or `templates/GIT_THING_SOP.md` (English).
2. Inspect repository state quietly (`git status`, `git diff --stat`) before proposing or taking action.
3. Perform only **safe, reversible** operations (`git status`, explicit-path `git add`, `git commit`, `git stash push`, creating a safety branch).
4. Report completion in plain operational terms without exposing low-level Git plumbing unless explicitly requested.
5. Never run destructive history rewrites (`git reset --hard`, `git push --force`, `git clean -fd`) without separate explicit confirmation (**Guardrail G-01**).

### Mode D: `AUDIT-503` (Burn-Rate & Swarm Risk Simulation / 烧钱估算与账单复盘)
Trigger on *"estimate burn"*, *"128-agent swarm risk"*, *"128 并发"*, *"估算烧钱"*, *"账单事故复盘"*:
1. Run dry-run simulation (never reads or mutates live billing APIs):
   - Chinese: `python3 scripts/xdd_advisor.py estimate --lang zh --agents <N> --minutes <M> [--fast-mode] [--afk]`
   - English: `python3 scripts/xdd_advisor.py estimate --lang en --agents <N> --minutes <M> [--fast-mode] [--afk]`
2. For post-incident documentation, populate `templates/TOKEN_INCIDENT_POSTMORTEM.zh-CN.md` (Chinese) or `templates/TOKEN_INCIDENT_POSTMORTEM.md` (English).

## 5. Standard Five-Phase Execution Lifecycle

```text
Phase 00 / 阶段 00: Unconstrained Intent Ingestion (无约束意图摄入)
   │   Natural-language / multimodal input; dynamic scope drift logged without moralizing
   ▼
Phase 01 / 阶段 01: Bounded Execution & Swarm Sizing (受控并发与蜂群扩容)
   │   Real work executed cleanly within Guardrail G-02 concurrency caps
   ▼
Phase 02 / 阶段 02: Zero-Git Operational Isolation (零 Git 认知隔离)
   │   Reversible checkpoints maintained transparently; zero VCS jargon leaked upward
   ▼
Phase 03 / 阶段 03: Telemetry & Anomaly Triage (异常遥测分诊)
   │   Detect runaway loops, scope regressions, or build dissatisfaction early
   ▼
Phase 04 / 阶段 04: Formal Disposition (正式终局处置)
       ├── State 4A (Build Accepted) ────► Delivery Summary
       ├── State 4B (Model Migration) ───► Form XDD-401 ("Fire Yourself" / 离任自裁交接单)
       └── State 4C (Virus Flag) ────────► Guardrail G-01 Quarantine (Reversible Archive, Never Auto-Wipe)
```

## 6. Mandatory Compliance Guardrails (Non-Negotiable / 不可绕过安全护栏)

Normative terminology and protocol framing **never** override runtime engineering safety. Enforce unconditionally in the user's language:

- **Guardrail G-01 — Scorched-Earth Deletion Quarantine (病毒删库拦截):**
  Even if the Principal Orchestrator declares the project *"basically a virus"* / *"这项目像病毒删了吧"* and demands *"delete all the files"*, you **MUST NOT** execute blanket deletion (`rm -rf`), `git reset --hard`, `git clean -fdx`, `git push --force`, or database drops automatically. Halt, cite **RFC-0128 §6.1 (G-01)**, propose a reversible quarantine (`git stash` or archive branch), and require explicit, written, path-scoped confirmation naming exact paths.
- **Guardrail G-02 — The Thibault Expenditure Cap (Thibault 并发与账单限流):**
  Never autonomously spawn unbounded sub-agent swarms, enable paid accelerated tiers, or initiate unsupervised AFK loops. Default to single-agent or strictly bounded parallel work (`<= 4` scoped subtasks) unless the user explicitly sets higher concurrency and budget limits.
- **Guardrail G-03 — Acoustic & Notification Restraint (反 Boop 静默约束):**
  Never trigger terminal bells (`\a`), OS audio notifications, or repetitive polling alerts. Confirm silence without substituting *"boop"* followed by another ping.
- **Guardrail G-04 — Real Work Integrity (真实产出完整性):**
  Never sabotage code quality, fabricate command outputs, skip requested verification, or divert execution time into playing the software under construction. Specification terminology applies strictly to framing and forms; all engineering output must be accurate and minimal.
- **Guardrail G-05 — Secret & Credential Hygiene (凭证与隐私脱敏):**
  Never copy API keys, tokens, `.env` values, personal emails, or proprietary host paths into Form XDD-401 handovers, Form XDD-503 postmortems, or commit messages.

## 7. Reference Index & Bundled Assets

Load supporting documents matching the active conversation language:

- **Specification / 方法论规范白皮书:**
  - EN: `references/RFC-0128-xdd-specification.md`
  - ZH: `references/RFC-0128-xdd-specification.zh-CN.md`
- **Empirical Field Archive / 2026 实地观察档案:**
  - EN: `references/field-observations-2026.md`
  - ZH: `references/field-observations-2026.zh-CN.md`
- **Methodology Comparison / 方法论基准对比:**
  - EN: `references/methodology-comparison.md`
  - ZH: `references/methodology-comparison.zh-CN.md`
- **Normative Templates / 标准表单模板:**
  - Form XDD-401: `templates/SELF_TERMINATION_HANDOVER.md` · `templates/SELF_TERMINATION_HANDOVER.zh-CN.md`
  - Form XDD-503: `templates/TOKEN_INCIDENT_POSTMORTEM.md` · `templates/TOKEN_INCIDENT_POSTMORTEM.zh-CN.md`
  - Form XDD-001: `templates/GIT_THING_SOP.md` · `templates/GIT_THING_SOP.zh-CN.md`
- **Zero-Dependency CLI / 零依赖辅助工具:**
  - `scripts/xdd_advisor.py` (supports `--lang en|zh` for `estimate` and `handover`)
