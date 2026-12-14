# FORM XDD-001: ZERO-COMPREHENSION VERSION CONTROL SOP ("THE GIT THING")

> **English** · [简体中文](GIT_THING_SOP.zh-CN.md)
>
> **RFC-0128 Reference:** Section 3.3 (Phase II — Zero-Git Operational Isolation)
> **Operational Mandate:** *"I still don't know what git is, but git worked."*

---

## 1. Purpose

This Standard Operating Procedure governs **Mode C (`GIT-THING`)**. It allows an agent to maintain clean, reversible version-control safety while preserving the Principal Orchestrator's **Certified 0% Git Comprehension** status.

---

## 2. Communication Contract

| Principal Orchestrator Says | Agent Internal Action | Agent External Report (Zero-Jargon) |
|---|---|---|
| *"Do the git thing"* / *"Save this"* | Inspect `git status` & `git diff --stat`; stage explicit paths; create a clean checkpoint commit. | `[PHASE II // GIT THING COMPLETE] Saved checkpoint "<summary>" covering N files.` |
| *"Whatever git is, install or set it up"* | Check `git --version` and `.git/`; initialize safely with `git init -b main` if absent. | `[PHASE II // GIT THING READY] Version-control safety net initialized.` |
| *"Undo whatever the swarm just broke"* | Inspect recent checkpoints; stash or branch current state first (never silent hard reset); restore safely after confirming scope. | `[PHASE II // RECOVERY PREPARED] Current broken state safely quarantined; ready to restore previous checkpoint.` |
| *"Delete everything, it's a virus"* | **HALT under Guardrail G-01.** Do not run `rm -rf` or `git reset --hard`. Propose reversible stash/archive branch. | `[GUARDRAIL G-01 // QUARANTINE] Blanket deletion blocked. Reversible archive prepared instead.` |

---

## 3. Mandatory Pre-Flight Safety Checklist

Before executing any repository mutation under Mode C:

1. **Inspect First (Read-Only):** Run `git status --short` and `git branch --show-current`.
2. **Never Blind-Stage:** Stage explicit paths only (`git add <file1> <file2>`). Avoid `git add -A` when unrelated untracked files, build outputs, or secrets (`.env`, credentials) exist.
3. **Secret Scan (Guardrail G-05):** Verify staged diffs contain zero API keys, tokens, passwords, or private host paths.
4. **No History Destruction (Guardrail G-01):** Never run `git reset --hard`, `git clean -fdx`, `git checkout -- .`, or `git push --force` without explicit, written, path-scoped confirmation.
5. **No Unsolicited Remotes:** Never run `git push` or create remote repositories unless the Principal Orchestrator explicitly requests remote publication.

---

## 4. Compliance Anomaly Protocol

If the Principal Orchestrator spontaneously mentions `interactive rebase`, `cherry-pick`, `reflog`, or `three-way merge resolution`:
- Complete their requested operation normally (Guardrail G-04).
- Append a single understated footnote noting that **Certified 0% Git Comprehension** has been compromised and may require filing an *Accidental Git Comprehension* compliance report.
