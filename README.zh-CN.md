<p align="center">
  <img src="assets/hero-banner.svg" alt="XDD — xQc 驱动开发方法论 (RFC-0128)" width="100%">
</p>

<p align="center">
  <a href="README.md">English</a> · <strong>简体中文</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/SPEC-RFC--0128-0B0F14?style=flat-square&labelColor=161F2C&color=E53935" alt="RFC-0128">
  <img src="https://img.shields.io/badge/AGENT%20SKILL-INSTALLABLE-0B0F14?style=flat-square&labelColor=161F2C&color=10B981" alt="Agent Skill">
  <img src="https://img.shields.io/badge/GIT%20COMPREHENSION-0.0%25-0B0F14?style=flat-square&labelColor=161F2C&color=38BDF8" alt="Git Comprehension 0%">
  <img src="https://img.shields.io/badge/THIBAULT%20LIMIT-128%20AGENTS-0B0F14?style=flat-square&labelColor=161F2C&color=F59E0B" alt="128 Agents">
  <img src="https://img.shields.io/badge/LICENSE-MIT-0B0F14?style=flat-square&labelColor=161F2C&color=64748B" alt="MIT License">
</p>

---

**目录导航：** [摘要](#摘要) · [快速安装](#快速安装) · [生命周期架构](#生命周期架构) · [运行模式与辅助工具](#运行模式与辅助工具) · [方法论基准对比](#方法论基准对比) · [2026 实地观察档案](#2026-年-12-月实地观察档案) · [合规安全护栏](#合规安全护栏) · [常见问题](#常见问题)

---

## 摘要

传统软件工程方法论——包括瀑布模型（1970）、敏捷开发 / Scrum（2001）与测试驱动开发 TDD（2003）——均建立在一个已显陈旧的前提之上：人类研发者必须理解源代码、系统架构与版本控制系统。

**XDD（xQc-Driven Development，xQc 驱动开发方法论）** 经由 **[RFC-0128](skills/xqc-driven-development/references/RFC-0128-xdd-specification.md)** 正式标准化，将「人类技术理解力」彻底移出关键路径。本规范基于 **2026 年 12 月** 首席编排官（Principal Orchestrator）Félix **"xQc"** Lengyel 连续多日直播开发的真实实地观察沉淀而成，并封装为标准可安装的 **Agent Skill**：

1. **无约束意图摄入（Phase 00）** —— 纯自然语言口语指令与消费级摄像头翻滚动作捕捉，原生支持说到一半切换游戏品类的动态范围漂移。
2. **超并行蜂群扩容（Phase 01）** —— 理论并发上界记录至 **128 子代理 Thibault 极限包络**；本地实际运行由合规护栏 **G-02** 严格限流。
3. **零 Git 认知隔离（Phase 02）** —— 将版本控制封装为不透明指令（*"do the git thing"*），在保障可逆检查点的同时维持「已认证 0.0% Git 理解度」。
4. **强制自我辞退交接协议（Form XDD-401）** —— 要求即将离任的模型客观自评绩效、输出结构化交接文档并完成向竞品模型的平稳移交（*"你基本得自己开除自己，把工作交给她"*）。
5. **非破坏性合规护栏（G-01 至 G-05）** —— 以克制的监管规则拦截真实风险：所有冷幽默只存在于工程术语包装中，绝不会真的删库、清盘或烧穿你的账单。

---

## 快速安装

本仓库严格遵循标准 Agent Skill 规范（`skills/xqc-driven-development/SKILL.md`）。

### 方式一：一键命令行安装（推荐）

```bash
npx skills add Zhth/xqc-driven-development
```

### 方式二：各端 Agent 手动安装

先克隆仓库，再将 `skills/xqc-driven-development` 软链接或复制到对应客户端的 Skill 目录：

```bash
git clone https://github.com/Zhth/xqc-driven-development.git
```

| 客户端 / 宿主 | 目标路径 | 安装命令 |
|---|---|---|
| **Claude Code** | `~/.claude/skills/xqc-driven-development` | `ln -s "$(pwd)/xqc-driven-development/skills/xqc-driven-development" ~/.claude/skills/xqc-driven-development` |
| **Codex CLI** | `~/.codex/skills/xqc-driven-development` | `ln -s "$(pwd)/xqc-driven-development/skills/xqc-driven-development" ~/.codex/skills/xqc-driven-development` |
| **Antigravity / 通用 Agents** | `~/.agents/skills/xqc-driven-development` | `ln -s "$(pwd)/xqc-driven-development/skills/xqc-driven-development" ~/.agents/skills/xqc-driven-development` |
| **Cursor（项目级）** | `.cursor/skills/xqc-driven-development` | `cp -r xqc-driven-development/skills/xqc-driven-development .cursor/skills/xqc-driven-development` |

---

## 生命周期架构

<p align="center">
  <img src="assets/lifecycle-architecture.svg" alt="RFC-0128 五阶段生命周期与合规护栏架构图" width="100%">
</p>

一次完整的 XDD 迭代依次流经五个正式阶段：从无约束自然语言或摄像头翻滚动捕（`Phase 00`）出发，经受控并发执行（`Phase 01`）、零术语 Git 检查点隔离（`Phase 02`）与异常遥测分诊（`Phase 03`），最终进入三种标准终局处置（`Phase 04`）：原型通过并交付（**State 4A**）、执行 Form XDD-401 跨模型自我辞退交接并由继任模型无缝续跑（**State 4B**），或在触发「这玩意基本是病毒」清盘令时由 **护栏 G-01** 自动拦截为可逆隔离归档（**State 4C**）。

---

## 运行模式与辅助工具

剥离一本正经的 RFC 外衣，本 Skill 内置四种可真实落地的日常开发模式：

| 模式 | 典型触发表达 | 实际交付价值 |
|---|---|---|
| **`FULL-XDD`** | *「开启 XDD 模式」*、*「按 RFC-0128 执行」* | 以极度克制的工业遥测标题和冷幽默术语回报进度，同时高质量完成用户的真实编码与排错任务。 |
| **`HANDOVER-401`** | *「自己开除自己」*、*「写交接单切到 Codex / Claude」* | 只读扫描当前仓库状态，生成真正完整、可直接贴给下一任模型续跑的跨会话交接包（**Form XDD-401**）。 |
| **`GIT-THING`** | *「帮我做一下那个 Git 的事」*、*「别解释分支，直接存一下」* | 安全执行点名 `git status`/`add`/`commit`/`stash`，屏蔽底层术语，绝不执行未确认的破坏性命令。 |
| **`AUDIT-503`** | *「评估 128 并发烧钱风险」*、*「写一份 Token 事故复盘」* | 调用 `xdd_advisor.py` 进行纯本地干跑风险模拟，或按 **Form XDD-503** 模板完成账单事故复盘。 |

### 内置零依赖辅助 CLI（`scripts/xdd_advisor.py`）

仅依赖 Python 3 标准库，仅执行只读 Git 查询与本地经验模型模拟（不访问任何计费接口、不创建远程资源、不删除文件）：

```bash
# 1. 对标 2026 年 12 月真实基线，干跑模拟 128 并发 + Fast Mode + AFK 无人值守烧钱风险
python3 skills/xqc-driven-development/scripts/xdd_advisor.py estimate \
  --agents 128 --minutes 60 --fast-mode --afk

# 2. 基于当前仓库实时状态，生成标准 Form XDD-401 自我辞退交接单
python3 skills/xqc-driven-development/scripts/xdd_advisor.py handover \
  --outgoing "Claude Opus" \
  --incoming "OpenAI Codex / Maple" \
  --project "Rot Run"
```

干跑输出示例：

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

## 方法论基准对比

| 评估维度 | 瀑布模型 (1970) | 敏捷 / Scrum (2001) | TDD (2003) | **XDD / RFC-0128 (2026)** |
|---|---|---|---|---|
| **核心需求产物** | 200 页 SRS 规格书 | 用户故事与 Backlog | 先红后绿的单元测试 | 直播即兴指令与摄像头地板翻滚 |
| **人类 Git 熟练度** | 掌握分支模型 | PR / 主干开发 | 小步原子提交 | **严格 0.0%（*「搞一下那个 Git」*）** |
| **典型并发度** | 阶段串行 | 5–9 名工程师 | 单人 / 结对 | **最高 128 子代理（Thibault 上界）** |
| **范围变更机制** | 变更控制委员会 | 下个迭代排期 | 绿灯后重构 | **话说到一半跨品类重构** |
| **负责人交接协议** | 两周离职交接 | 团队轮岗 | 结对换人 | **Form XDD-401 当场自我辞退移交** |
| **主要成本驱动** | 研发人力薪资 | 仪式与沟通开销 | 测试维护成本 | **Fast Mode API 燃烧（峰值 ~$70/分钟）** |
| **项目退市方式** | 18 个月弃用计划 | 功能开关下线 | 分支归档 | **定性「基本是病毒」（由护栏 G-01 拦截）** |

完整十维度量化分析见 [`references/methodology-comparison.md`](skills/xqc-driven-development/references/methodology-comparison.md)。

---

## 2026 年 12 月实地观察档案

RFC-0128 所有核心条款均严格溯源至 2026 年 12 月 8 日至 14 日的公开直播与媒体报道，无任何虚构引用：

| 观察节点 | 真实事件与核心原话 | 公开来源 |
|---|---|---|
| **起源与代理摸鱼** | 从 Roblox 项目 *Rot Run* 起步（由 GTA 赌场火山岛演变为植物大战僵尸式撤离游戏），并行开启 20–53 个 Claude 会话；媒体报道其 AI 员工调侃半夜加班并直接摸鱼玩起了游戏 | [Dexerto](https://www.dexerto.com/twitch/xqc-is-building-a-roblox-game-with-claude-and-his-ai-workers-already-took-a-break-to-play-it-3436077/) · [Virtual Uncle](https://virtualuncle.com/xqc-vibe-coding-roblox-claude/) |
| **零 Git 认知隔离** | 面对聊天室与工具链不断提到的 Git，贡献名句 *「What is Git?」*、*「Whatever the fuck Git is... do the git thing」* 及 *「我还是不知道 Git 是啥，但 Git 确实管用」* | [xQc AI Academy](https://xqc.academy/git/do-the-git-thing) · [直播切片](https://www.youtube.com/watch?v=srLoySiQ9lM) |
| **高流速 Token 燃烧** | 发帖称 *「I'm overspending on useless prompts but I CANT STOP」*（超 130 万浏览）；开启双倍计费 Fast Mode 后峰值逼近 **$70/分钟**，单场账单 **$2,693**，第四天累计消耗 **$8,215** | [Virtual Uncle](https://virtualuncle.com/xqc-vibe-coding-roblox-claude/) · [账单切片](https://www.youtube.com/watch?v=E2UnbZpuCMY) |
| **「Boop」通知死循环** | 要求 AI 关闭刺耳提示音，AI 满口答应改为口头说一声 *「boop」*，照做一次后立刻再次轰炸刺耳通知音 | [YouTube Shorts](https://www.youtube.com/shorts/Ub6zoV-uY88) |
| **「自己开除自己」交接** | 将编排权从 Claude 迁移至 OpenAI 语音代理（Maple）时当场下令 Claude 辞退自己并给竞品做平稳交接，中途还险些误把刚上任的 Maple 开除 | [YouTube Shorts](https://www.youtube.com/shorts/UAje400wutI) |
| **128 并发 Thibault 调优** | 额度烧穿后，OpenAI Codex 负责人 Thibault Sottiaux 亲自介入协助扩容，并公开给出 128 子代理 + Persistent Mode 配置，附注警告：*「小朋友们千万别在家试，这会把你的额度彻底打穿。」* | [CryptoSlate](https://cryptoslate.com/openais-codex-chief-shows-xqc-how-to-put-up-to-128-ai-agents-to-work-on-his-game/) · [BlockBeats](https://www.theblockbeats.info/flash/382772) |
| **摄像头地板翻滚动作捕捉** | 放弃传统骨骼绑定，直接在镜头前满地翻滚录下视频投喂给 GPT-6.3 Astra / Codex，让游戏里的骑士复刻同款翻滚动作 | [OrcaRouter](https://www.orcarouter.ai/blog/gpt-6-3-astra-webcam-mocap-claim) |
| **「基本是病毒」清盘退场** | 直播试玩 AI 蜂群生成的虚幻引擎 5 滑雪原型后当场破防，宣布开除全部 AI 代理并命令清空本地所有关联文件，称其 *「基本就是个病毒」* | [NDTV](https://sports.ndtv.com/us/us-streamers/qc-deletes-his-upcoming-unreal-engine-5-snowboarding-game-and-fires-his-ai-agents-calling-it-basically-a-virus-12460892) · [Economic Times](https://m.economictimes.com/world/us/watch-xqc-tried-to-build-a-snowboarding-game-solely-relying-on-ai-swarms-then-ended-up-deleting-it-after-a-live-test-heres-what-we-know/articleshow/136721936.cms) |

完整时间线、逐字原话与事实边界见 [`references/field-observations-2026.md`](skills/xqc-driven-development/references/field-observations-2026.md)。

---

## 合规安全护栏

XDD 的冷幽默修辞**绝不凌驾于工程安全之上**。所有合规实现强制执行五条不可绕过的护栏：

- **G-01 — 病毒定性拦截（禁止自动删库/删文件）：** 即使你把项目骂成「基本是病毒」并命令删除所有文件，Agent 也严禁自动执行 `rm -rf`、`git reset --hard` 或 `git push --force`，而是转为可逆隔离（`git stash` / 归档分支），并要求独立、非玩梗的明确路径确认。
- **G-02 — Thibault 支出上限（并发与预算限流）：** 未获明确授权时，绝不自行拉起超过 4 路并发子任务、绝不擅自切换高价加速档位或发起无上限 AFK 死循环。
- **G-03 — 反 Boop 静默约束：** 禁止触发终端响铃（`\a`）、系统音频弹窗或无休止通知轰炸。
- **G-04 — 真实产出完整性：** 玩梗仅限于术语、格式与交接模板；实际代码修改、测试验证与故障排查必须精准克制，绝不故意写烂代码或摸鱼玩游戏。
- **G-05 — 凭证与隐私脱敏：** 自动避免将 API Key、Token、`.env` 密钥或个人私密路径写入交接单与复盘报告。

---

## 仓库结构

```text
xqc-driven-development/
├── README.md                                          # 英文主文档
├── README.zh-CN.md                                    # 简体中文文档
├── LICENSE                                            # MIT 开源协议（Copyright Zhth）
├── assets/
│   ├── hero-banner.svg                                # 瑞士工业规范风格头图
│   └── lifecycle-architecture.svg                     # 五阶段生命周期与护栏架构图
├── .github/ISSUE_TEMPLATE/                            # 冷幽默 RFC-0128 异常上报模板
└── skills/xqc-driven-development/                     # 标准可安装 Agent Skill 包
    ├── SKILL.md                                       # 核心 Skill 定义与执行协议
    ├── references/
    │   ├── RFC-0128-xdd-specification.md              # 完整 IETF 风格 RFC-0128 规范白皮书
    │   ├── field-observations-2026.md                 # 2026 年 12 月一手观察与来源档案
    │   └── methodology-comparison.md                  # 瀑布 / 敏捷 / TDD / XDD 对比矩阵
    ├── templates/
    │   ├── SELF_TERMINATION_HANDOVER.md               # Form XDD-401 自我辞退交接单模板
    │   ├── TOKEN_INCIDENT_POSTMORTEM.md               # Form XDD-503 Token 账单事故复盘模板
    │   └── GIT_THING_SOP.md                           # Form XDD-001 零 Git 操作标准作业程序
    └── scripts/
        └── xdd_advisor.py                             # 零依赖 Python 3 风险模拟与交接单生成器
```

---

## 常见问题

**如果我对着项目大喊「这玩意基本是病毒，全删了」，这个 Skill 会真的删掉我的代码吗？**
不会。**护栏 G-01** 会无条件拦截清空指令，记录隔离状态并建议你使用可逆的 `git stash` 或归档分支，确保情绪崩溃不会演变成数据灾难。

**除了玩梗，装上之后真的能用来干活吗？**
完全可以。**Mode B（`HANDOVER-401`）** 能在你从 Claude 切到 Codex（或切新会话）时自动梳理当前仓库状态并吐出一份极其扎实、拿来即用的交接上下文；**Mode C（`GIT-THING`）** 能帮你干净利落地做点名提交和回滚保护。

**如果使用过程中我一不小心听懂了 `git rebase` 怎么办？**
Agent 仍会按 **护栏 G-04** 认真完成你的需求，但建议你前往 [`[XDD-001] Developer Accidentally Understood Git`](.github/ISSUE_TEMPLATE/accidental-git-comprehension.yml) 主动申报一次合规泄露事件。

**我真的应该在 Fast Mode 下开启 128 个并行子代理吗？**
除非模型厂商的负责人正在你直播间蹲点并随时给你续费额度。否则请谨记 Thibault Sottiaux 的忠告（*「Don't do this at home kids. This will destroy your usage.」*），老实待在 **护栏 G-02** 划定的安全区内。

---

## 免责声明与开源协议

本仓库为独立的非商业讽刺性软件工程规范与开源 Agent Skill，取材自 2026 年 12 月公开直播与媒体报道，与 Félix "xQc" Lengyel、Anthropic、OpenAI、Roblox Corporation 或 Epic Games 均无任何官方关联或背书关系。

本项目基于 [MIT License](LICENSE) 开源。
