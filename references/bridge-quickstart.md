# 3-Minute MCP Bridge Quickstart

`codex-antigravity-dialogue` provides the execution protocol and offline diagnostics (`scripts/doctor.py`). It binds only to observable MCP tool schemas, status flags, and receipt semantics—never to a single npm package name. The steps below use [`@minhspark/codex-mcp-bridge`](https://github.com/buidangminh23/codex-mcp-bridge) (Node.js `>= 22.13`) as the upstream reference example; compatible MIT-licensed forks/packages that preserve upstream copyright notices and expose the same server keys and tool contracts work with identical instructions.

Follow the 3 steps below on a fresh Windows or macOS machine to connect **OpenAI Codex Desktop** and **Google Antigravity Desktop** end-to-end.

---

## Step 1: Install the MCP Bridge Package & Register Both Desktops

Ensure **Node.js `>= 22.13`** is installed (`node -v`), then install the upstream bridge CLI and run its built-in Desktop registrars:

```powershell
# 1. Install the upstream MCP bridge CLI globally
npm install -g @minhspark/codex-mcp-bridge

# 2. Register antigravity-bridge (Codex side) and agent-bridge (Antigravity side)
antigravity-mcp-bridge-install

# 3. Register codex-native-relay (required for reverse Antigravity -> Codex delivery)
codex-native-relay-install
```

Restart **Codex Desktop** and **Google Antigravity Desktop** once after registration so both apps load the newly registered MCP servers.

---

## Step 2: Expected Minimal Config Structure (Reference Template)

If you prefer inspecting or maintaining config entries manually (or diagnosing a custom installation path), verify that the following server keys exist in your active host configuration files. Keep your own installed binary/module paths—never copy another machine's paths.

### 1. OpenAI Codex (`<CODEX_HOME>/config.toml`, default `~/.codex/config.toml`)

```toml
[mcp_servers.antigravity-bridge]
command = "antigravity-mcp-bridge"
args = []

[mcp_servers.antigravity-bridge.env]
ANTIGRAVITY_BRIDGE_CALLER = "codex"

[mcp_servers.codex-native-relay]
command = "codex-native-relay"
args = []
```

*(Note on offline verification depth in `scripts/doctor.py` and `--check-bridge`: global CLI shims such as `command = "antigravity-mcp-bridge"` check command presence on `PATH` and report `ENTRY_NOT_CHECKED` / `overall="incomplete"` without executing the launcher; `node` + an absolute `.mjs`/`.js` entry verifies both binary and entry file for `overall="inspected"`; `node` + `mcp-supervisor.mjs <worker>` additionally verifies the sibling worker file. `doctor.py` also checks the default server keys `antigravity-bridge`, `codex-native-relay`, and `agent-bridge`.)*

### 2. Google Antigravity (`~/.gemini/antigravity/mcp_config.json`)

```json
{
  "mcpServers": {
    "agent-bridge": {
      "command": "node",
      "args": [
        "<path-to-codex-mcp-bridge>/src/mcp-supervisor.mjs",
        "antigravity-outbound-bridge.mjs"
      ]
    }
  }
}
```

---

## Step 3: Install This Skill to Both Hosts & Run Offline Precheck

From the cloned `codex-antigravity-dialogue` repository, run one command to install all allowlisted skill files into **both** Codex and Antigravity and execute a zero-network, redacted config check:

```powershell
python scripts/install_skill.py --target both --check-bridge
```

Or check individual configuration files directly with `scripts/doctor.py`:

```powershell
# Check Codex config.toml (read-only, auto-redacts paths and tokens)
python scripts/doctor.py --host codex --config "<active-codex-config.toml>"

# Check Antigravity mcp_config.json (read-only, auto-redacts paths and tokens)
python scripts/doctor.py --host antigravity --config "<active-antigravity-mcp_config.json>"
```

- If `overall` is `"blocked"`, inspect the reported diagnostic code in [diagnostics.md](diagnostics.md).
- Once both apps are open on your project, start a new chat in Codex and run a read-only status check:

```text
Use $codex-antigravity-dialogue to inspect the current Desktop bridge status and visible Antigravity conversations. Read-only check only; do not send test messages.
```

---

## Stock Bridge vs. Cross-Project Routing

| Bridge Runtime | Supported Scope | How the Skill Detects It |
| --- | --- | --- |
| **Stock `@minhspark/codex-mcp-bridge` (`2.3.2`)** | **Same-project Desktop chats** (`sender.cwd == targetCwd`): both Codex and Antigravity open the same project folder | Default mode when cross-project capability flags are absent |
| **Compatible Bridge Fork / Runtime** | **Same-project or cross-workspace Desktop chats** (exposing the required MCP tool schemas; if derived from `@minhspark/codex-mcp-bridge`, retain upstream MIT copyright & license notices) | Cross-project routing is enabled **only** when live status explicitly reports `desktop.crossProjectDiscovery=true`, `desktop.receiptProjectFields=true`, `outbound.targetCwdRequired=true` (Codex) and `codexScope="all-saved-local-projects"`, `targetCwdRequired=true` (Antigravity) |

Installing this skill never modifies your bridge runtime or weakens native account/workspace verification.
