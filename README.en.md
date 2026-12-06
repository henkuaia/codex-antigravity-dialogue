<div align="center">

# codex-antigravity-dialogue

**A portable `SKILL.md` workflow for direct, verified task handoffs and code reviews between OpenAI Codex Desktop and Google Antigravity Desktop**<br/>
*Works natively on Windows & macOS · Stay inside your official Desktop apps · Wake idle chats on demand without pre-armed background `wait` loops · Zero duplicate resends or fake completions*

<p>
  <a href="README.md">简体中文</a> · <strong>English</strong>
</p>

[![Release](https://img.shields.io/badge/Release-v0.1.3-2563eb?style=flat-square)](https://github.com/henkuaia/codex-antigravity-dialogue/releases/tag/v0.1.3)
[![Agent Skills](https://img.shields.io/badge/Standard-SKILL.md-0d9488?style=flat-square)](SKILL.md)
[![Hosts](https://img.shields.io/badge/Desktop_Hosts-Codex_%E2%86%94_Antigravity-7c3aed?style=flat-square)](#how-it-works)
[![One-Click Install](https://img.shields.io/badge/Installer-Dual--Host_1--Command-0284c7?style=flat-square)](#3-minute-quickstart)
[![Offline Doctor](https://img.shields.io/badge/Doctor_CLI-Python_3.11%2B_Stdlib-d97706?style=flat-square)](#offline-read-only-diagnostics)
[![Tests](https://img.shields.io/badge/Verification-37_Unit_Tests_%2B_12_Scenarios-16a34a?style=flat-square)](#verification--compatibility)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](LICENSE)

<br/><br/>

<img src="assets/architecture.svg" alt="Two-way Desktop dialogue and verified handoffs between OpenAI Codex and Google Antigravity" width="860">

</div>

---

## Why This Skill Exists (Positioning vs. Alternatives)

You shouldn't have to switch into a brand-new wrapper app (many GUI orchestrators are macOS-only), nor remember to pre-arm a background `wait` listener inside every Antigravity window ahead of time. If you simply want to stay inside **native Windows or macOS Desktop windows**, speak one sentence in plain language, **wake a specific idle chat on demand** to review your code, and never interrupt an active training/research chat — this skill is built for that exact workflow:

| Approach | Typical Design | Best For | Where `codex-antigravity-dialogue` Fits |
| :--- | :--- | :--- | :--- |
| **Standalone GUI Orchestrators** | Native macOS multi-agent wrapper apps (e.g. Chief) | macOS users who prefer managing multiple harnesses from a dedicated hub UI | **Cross-platform (verified on Windows) + zero UI switch**: stay 100% inside official Codex Desktop & Antigravity Desktop |
| **Local Mail / Doorbell Buses** | Pull-only JSONL `mail` + receiver-armed `wait` loops (e.g. `cpr`) | Multi-provider isolation, multi-agent broadcasts, zero external server pushes | **Zero pre-armed `wait` on Antigravity**: wakes an idle Antigravity Desktop chat directly on demand via MCP Bridge |
| **Raw MCP Bridge Calls** | `@minhspark/codex-mcp-bridge` without a protocol skill | Manual low-level debugging with explicit tool names and arguments | **Production behavioral guardrails**: tuple routing, busy-chat protection, idempotent `Handoff Ledger`, and 4-layer truth reporting |

---

## 4 Guardrails Against Common Multi-Agent Failures

1. **Exact Tuple Routing (`(conversationId, title, projectCwd)`)**: Binds each discovered chat to its own `projectCwd` (supporting cross-workspace handoffs when runtime capability flags are present), never spams the first listed chat, never interrupts a busy session, and never substitutes CLI workers for Desktop chats.
2. **Single Idempotent UUID + `Handoff Ledger`**: Assigns one UUID per intentional send. On timeout, emits a compact `Handoff Ledger` in chat so the next turn resumes cleanly without resending or triggering `"ack -> thanks -> welcome"` loops.
3. **4-Layer Evidence Reporting**: Separates **L1 Precondition** (bridge online) → **L2 Transport** (`accepted`/`delivered`) → **L3 Correlated Reply** (`Reply-To: <UUID>`) → **L4 Task Outcome** (`unknown`, `needs input`, `reported complete`, `failed`). Never claims `accepted` means the review is done.
4. **Asymmetric Route Handling**: Automatically handles one-step Codex retrieval vs. two-step Antigravity retrieval (`read_agent_delivery` + `read_agent_task` correlated by `Reply-To`), preventing stale historical answers from being mistaken for fresh replies.

---

<a id="3-minute-quickstart"></a>
## 3-Minute Quickstart

### Step 1: Set Up the MCP Bridge (Skip if Already Installed)

Install an MCP bridge exposing the required Desktop operations — shown below with the upstream reference [`@minhspark/codex-mcp-bridge`](https://github.com/buidangminh23/codex-mcp-bridge) (Node.js `>= 22.13`; compatible MIT-attributed forks work identically — see [3-Minute MCP Bridge Quickstart](references/bridge-quickstart.md)):

```powershell
npm install -g @minhspark/codex-mcp-bridge
antigravity-mcp-bridge-install
codex-native-relay-install
```

*(Restart Codex Desktop and Antigravity Desktop once so the registered MCP servers load.)*

### Step 2: Install This Skill to Both Hosts in One Command

```powershell
git clone https://github.com/henkuaia/codex-antigravity-dialogue.git
cd codex-antigravity-dialogue
python scripts/install_skill.py --target both --check-bridge
```

### Step 3: Talk to It Naturally

Open a new chat in Codex Desktop (invoke `$codex-antigravity-dialogue`) or Antigravity Desktop:

```text
Use $codex-antigravity-dialogue to send src/trainer.py to the idle Antigravity chat titled "Experiment Review" for a read-only check on data-leakage risks. Do not modify any files or start training, and bring back its correlated reply.
```

---

<a id="how-it-works"></a>
## How It Works

Uses **Progressive Disclosure**: the agent loads [`SKILL.md`](SKILL.md) first and reads [`references/`](references/installation.md) only on demand.

- [`SKILL.md`](SKILL.md) — 3-stage execution protocol (`Preflight → Dispatch → Correlate`) & 4-layer reporting rules
- [`references/bridge-quickstart.md`](references/bridge-quickstart.md) — 3-minute `@minhspark/codex-mcp-bridge` setup & config templates
- [`references/installation.md`](references/installation.md) — Dual-host skill root discovery & MCP prerequisites
- [`references/handoffs.md`](references/handoffs.md) — 5 preflight invariants, handoff prompt contract, and `Handoff Ledger`
- [`references/diagnostics.md`](references/diagnostics.md) — Structured diagnostic codes & remediation
- [`references/compatibility.md`](references/compatibility.md) — Verified scope matrix & cross-project capability flags

---

<a id="offline-read-only-diagnostics"></a>
## Offline Read-Only Diagnostics (`scripts/doctor.py`)

Zero-network, Python 3.11+ stdlib checker that automatically redacts local paths, environment variables, tokens, and conversation payloads:

```powershell
python scripts/doctor.py --host codex --config "<active-codex-config.toml>"
python scripts/doctor.py --host antigravity --config "<active-antigravity-mcp_config.json>"
```

---

<a id="verification--compatibility"></a>
## Verification & Compatibility

Run all 37 unit tests and build the clean 9-file distributable ZIP (`dist/codex-antigravity-dialogue-v0.1.3.zip`):

```powershell
python -m unittest discover -s tests -v
python scripts/package.py
```

See [references/compatibility.md](references/compatibility.md) for live Windows test evidence (`2026-11-16` two-way same-project, `2026-11-17` cross-project forward, and `2026-12-06` cross-project reverse round trip) and stock vs. cross-project runtime boundaries.

---

<div align="center">

**[MIT License](LICENSE)** · Copyright (c) 2026 [henkuaia](https://github.com/henkuaia)

</div>
