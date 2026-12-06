<div align="center">

# codex-antigravity-dialogue

**让 OpenAI Codex 与 Google Antigravity（反重力）在桌面端直接对话、互相审代码与交接任务的 Agent Skill**<br/>
*Windows / macOS 原生窗口直连 · 不用换新客户端 · 免提前挂后台 `wait` 随叫随醒 · 防串门 / 防重发 / 防假报完成*

<p>
  <strong>简体中文</strong> · <a href="README.en.md">English</a>
</p>

[![Release](https://img.shields.io/badge/Release-v0.1.3-2563eb?style=flat-square)](https://github.com/henkuaia/codex-antigravity-dialogue/releases/tag/v0.1.3)
[![Agent Skills](https://img.shields.io/badge/Standard-SKILL.md-0d9488?style=flat-square)](SKILL.md)
[![Hosts](https://img.shields.io/badge/Desktop_Hosts-Codex_%E2%86%94_Antigravity-7c3aed?style=flat-square)](#双端架构与非对称路由)
[![One-Click Install](https://img.shields.io/badge/Installer-Dual--Host_1--Command-0284c7?style=flat-square)](#快速安装到两端宿主)
[![Offline Doctor](https://img.shields.io/badge/Doctor_CLI-Python_3.11%2B_Stdlib-d97706?style=flat-square)](#零联网只读诊断)
[![Tests](https://img.shields.io/badge/Verification-37_Unit_Tests_%2B_12_Scenarios-16a34a?style=flat-square)](#兼容范围与验证矩阵)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](LICENSE)

<br/><br/>

<img src="assets/architecture.svg" alt="Codex 与 Google Antigravity（反重力）桌面端双向传话与任务交接示意" width="860">

<br/><br/>

[**30 秒看懂它是干嘛的**](#30-秒看懂它是干嘛的) ·
[**生态定位对比**](#和其他多-agent-协作方案有什么区别) ·
[**防住哪 4 种翻车**](#为什么需要本-skill) ·
[**3 分钟从零跑通**](#快速安装到两端宿主) ·
[**日常指令（复制即用）**](#按场景使用指令库) ·
[**工作流程**](#双端架构与非对称路由) ·
[**连不上？一键体检**](#零联网只读诊断) ·
[**验证与兼容说明**](#兼容范围与验证矩阵)

</div>

---

<a id="30-秒看懂它是干嘛的"></a>
## 30 秒看懂它是干嘛的

平时你同时开着 **Codex 桌面版** 和 **Google Antigravity（反重力）桌面版** 写代码、改论文或跑实验时，如果一边写完了想让另一边帮忙挑毛病，往往得自己**手动在两个软件之间来回复制粘贴**。

如果电脑上已经配好了两边互通的 MCP 桥接服务（Bridge），这个 Skill 就是给两边 AI 看的 **“跨软件沟通与防翻车说明书”**。装上之后，你只要在当前窗口里直接说人话：

```text
💬 你在 Codex 窗口里说：
“用 $codex-antigravity-dialogue，把 src/trainer.py 发给反重力里那个叫‘实验审阅’的窗口，
让它只读检查一下有没有数据泄漏风险，不要改任何文件，审完把结果拿回来告诉我。”
```

AI 就会自动帮你把下面 3 件事办妥：
1. **先认门（找准窗口）**：去查一下哪个窗口叫“实验审阅”、当前空不空闲、属于哪个项目文件夹——绝不瞎猜列表第一个窗口，也不会打断正在跑实验的窗口。
2. **派过去（一单一号）**：给这次任务生成一个专属单号，把“谁发的、要看哪个文件、什么不准动”写得清清楚楚发过去，只发一次，绝不重复刷屏。
3. **拿回信（实话实说）**：等对方在它自己的窗口里回答完，把**对上单号的新回复**取回来总结给你；如果对方还在忙，就给你留一张小纸条（台账），你下一句说“继续看它回没回”就能接着查。

---

<a id="和其他多-agent-协作方案有什么区别"></a>
## 和其他多 Agent 协作方案有什么区别？（精准生态位）

不想为了多 Agent 协作专门换一个新客户端（何况很多 GUI 总控台只支持 Mac），也不想每次提前在反重力窗口里手动挂一条后台 `wait` 监听进程——如果你只想要在 **Windows / macOS 原生桌面窗口**里，临时起意说一句人话，就能**直接点名推醒对面空闲窗口**帮你审代码、且绝不打断正在跑实验的窗口，这个 Skill 就是为你准备的：

| 方案类型 | 代表做法 | 适合谁 | 本 Skill（`codex-antigravity-dialogue`）的差异化切口 |
| :--- | :--- | :--- | :--- |
| **独立 GUI 总控客户端** | 原生桌面多 Agent 编排器（如 macOS 端 Chief） | 习惯在单一新客户端里集中管理多个 CLI/桌面会话的 Mac 用户 | **不挑系统（Windows 真机打通）+ 不换壳子**：100% 留在你熟悉的 Codex Desktop 与反重力官方界面里直接对话 |
| **本地文件邮箱 / 门铃总线** | JSONL 离线 `mail` + 接收方挂起后台 `wait` 监听（如 `cpr`） | 多 Provider 隔离、多 Agent 广播签收、不想向外部进程推消息的场景 | **反重力端免提前挂 `wait`、随叫随醒**：走 MCP Bridge 原生桌面直连，对面窗口哪怕静静躺着没挂任何后台进程，也能一句话直接点名唤醒并取回结果 |
| **裸调底层 MCP Bridge** | 只装了 `codex-mcp-bridge`，没配行为协议 Skill | 手动指定底层工具名与全部参数的调试场景 | **补齐防翻车护栏**：自动锁死 `(窗口ID, 标题, 项目目录)`、防打断忙窗口、超时留台账防重发、严格区分 `accepted` 与“活真干完” |

---

<a id="为什么需要本-skill"></a>
## 为什么需要本 Skill？（帮你防住 4 种最常见的 AI 传话翻车）

如果直接让两个桌面 AI 裸调桥接接口，它们经常会犯“乱发窗口、卡住狂发、没干完瞎报喜”的毛病。这个 Skill 专门给它们戴上了 4 道护栏：

| 平时最怕遇到的翻车 | 没装 Skill 时 AI 容易干出的蠢事 | 装了 `codex-antigravity-dialogue` 后的保护效果 |
| :--- | :--- | :--- |
| **1. 发错窗口、跨项目串门** | 不看窗口标题就往列表第一个聊天里乱发；或者跨文件夹派活时传错工作目录（`cwd`）直接报错；遇忙还偷偷跑后台命令行凑数 | **认准“窗口 ID + 标题 + 所属项目路径”三件套**：发之前先核对目标窗口自己的项目路径，支持跨项目派活；对方正忙就停手汇报，绝不乱开新窗口，也绝不拿后台命令行（CLI Worker）冒充桌面聊天 |
| **2. 卡住就疯狂重发 / 两边无限客套死循环** | 等几秒没拿到回复，就换个新单号重复派同一份活；或者收到消息后自动回一句“已收到”，两边“收到→谢谢→不客气”死循环互发 | **一单一号 + 超时记账**：每条任务绑定唯一单号（UUID），超时没回先留一张台账（`Handoff Ledger`），下次直接顺着原单查；默认在各自窗口内作答，严禁未授权自动回拨 |
| **3. 把“消息发过去了”吹成“活已经干完了”** | 只要看到桥接服务在线，或者接口返回 `accepted`（已接收），就立刻骗你说“对方已经全部审完/改好了” | **四步实话实说（四层证据阶梯）**：严格分清 ① 桥接连上了 → ② 消息送进窗口了 → ③ 拿到本轮新回复了 → ④ 活到底干完没有（对方如果反问你问题，会如实报“等你拍板”，绝不谎报完成） |
| **4. 反重力发给 Codex 后拿不到正文或读错旧消息** | 两边软件底层的取回接口并不一样——反重力发给 Codex 后只查投递回执是拿不到回复正文的，或者去读对话时把上一轮的老回答当成刚回的 | **自动适配两边不同的取回方式 + 单号核对**：Codex 发给反重力一步取回；反重力发给 Codex 自动走“先看送达回执 → 再去目标窗口读正文 → 核对 `Reply-To` 单号”，绝不拿旧回复糊弄你 |

---

<a id="快速安装到两端宿主"></a>
## 3 分钟从零跑通（底层 Bridge + 双端一键安装）

### 第 1 步：配好底层 MCP 桥接服务（已装过可跳过）

本仓库提供给 AI 执行的 **通信协议护栏 + 本地体检工具**，协议本身只认 MCP 工具签名、能力标志与回执语义，不绑死单一包名。下面以开源上游实现 [`@minhspark/codex-mcp-bridge`](https://github.com/buidangminh23/codex-mcp-bridge)（需 Node.js `>= 22.13`）为例演示双端注册（若使用暴露相同 MCP 接口契约的 MIT 衍生版，请保留上游版权声明；完整配置模板与排障见 [3 分钟 MCP Bridge 保姆级指南](references/bridge-quickstart.md)）：

```powershell
npm install -g @minhspark/codex-mcp-bridge
antigravity-mcp-bridge-install
codex-native-relay-install
```

*(注册完成后重启一次 Codex Desktop 与反重力 Desktop，使新注册的 MCP 服务生效。)*

### 第 2 步：一行命令把本 Skill 同步装进两端软件

克隆本仓库后，直接运行自带的跨平台双端安装脚本 [`scripts/install_skill.py`](scripts/install_skill.py)（纯 Python 3.11+ 标准库，自动把白名单文件同步进 Codex 与反重力的 `skills` 目录，并顺带做一次零联网配置预检）：

```powershell
git clone https://github.com/henkuaia/codex-antigravity-dialogue.git
cd codex-antigravity-dialogue
python scripts/install_skill.py --target both --check-bridge
```

<details>
<summary>点击查看：默认安装路径或手动打包 ZIP 安装方式</summary>

- **OpenAI Codex 桌面端**：默认安装至 `<CODEX_HOME>/skills/codex-antigravity-dialogue/`（未设环境变量时为 `~/.codex/skills/codex-antigravity-dialogue/`）。平时输入 **`$codex-antigravity-dialogue`** 即可调用。
- **Google Antigravity（反重力）桌面端**：默认安装至 `~/.gemini/config/skills/codex-antigravity-dialogue/`。平时直接说 **“用 `codex-antigravity-dialogue` 帮我……”** 即可调用。
- 如果你想生成独立可分发的纯净 ZIP 安装包（含全部 9 个运行时文件）：
  ```powershell
  python scripts/package.py
  # 输出：dist/codex-antigravity-dialogue-v0.1.3.zip
  ```

</details>

### 第 3 步：开个新对话试试

文件装好后，在软件里刷新 Skill 列表或新开一个聊天窗口即可生效。详细的自定义目录说明见 [安装与前置指南](references/installation.md) 与 [3 分钟 MCP Bridge 保姆级指南](references/bridge-quickstart.md)。

---

<a id="按场景使用指令库"></a>
## 日常怎么跟它说话？（5 个高频场景，复制即用）

> [!TIP]
> **只看状态不发消息**是 100% 只读安全的；需要**真发消息派活**时，在话里告诉它要发给哪个窗口、允许对方看或改什么即可。

### 场景 1：先看看两边连上没有、能不能看到对方的窗口（只读，不发消息）

**日常一句话说法：**
```text
用 $codex-antigravity-dialogue 帮我看看现在跟反重力连上没有，能看到哪些窗口？只检查状态，别发测试消息。
```

<details>
<summary>点击查看：更严谨的完整检查指令</summary>

```text
请使用 $codex-antigravity-dialogue 检查当前桌面桥接状态、跨项目能力标志与可见对话列表。
只做只读检查，不要发送任何测试消息，不要修改配置文件，并区分正向就绪、反向就绪与是否具备跨项目路由能力。
```

</details>

### 场景 2：发个“暗号”测一下单向能不能收到回复（Echo 连通测试）

**日常一句话说法：**
```text
用 $codex-antigravity-dialogue 给空闲的 [填写目标窗口标题或ID] 发个最小 echo 测试，看它能不能原样回过来，别改任何文件。
```

<details>
<summary>点击查看：更严谨的单向测试指令</summary>

```text
请使用 $codex-antigravity-dialogue，向已确认空闲的目标对话 [填写目标对话标题或ID] 发送一次最小 echo 测试。
请绑定发现到的 (conversationId, title, projectCwd) 元组并将 cwd 设为目标对话的 projectCwd，生成唯一 Request UUID 与测试标记，禁止修改文件或运行实验，收到关联回复后按四层证据阶梯汇报。
```

</details>

### 场景 3：让对面的窗口帮忙审代码 / 审论文方案（最常用！）

**日常一句话说法：**
```text
用 $codex-antigravity-dialogue，把 [填写文件名或路径] 发给空闲的 [反重力 / Codex] 窗口 [填写窗口标题或ID] 做只读审阅。
让它重点挑一下逻辑漏洞和边界问题，不准改文件、不准跑实验，审完把它的结论拿回来告诉我。
```

<details>
<summary>点击查看：带完整任务契约的审阅交接指令</summary>

```text
请使用 $codex-antigravity-dialogue，将 [填写文件名或模块路径] 交接给空闲的 [反重力 / Codex] 对话 [填写目标对话标题或ID] 进行只读审阅。
任务范围：仅审查潜在边界条件与逻辑漏洞，严禁修改任何文件、严禁启动训练或额外派单。
请按 references/handoffs.md 的紧凑模板发送（传入目标对话的 projectCwd 作为 cwd，并要求对方在回复顶部标注 Reply-To: <Request UUID>），取回关联回复后向我汇报审阅结论与验证边界。
```

</details>

### 场景 4：刚才等超时了，接着看对方回没回（绝不重复派活）

**日常一句话说法：**
```text
接着用 $codex-antigravity-dialogue 查一下刚才发出去的那条任务对方回没回，顺着刚才的单号查，千万别重新发一遍。
```

<details>
<summary>点击查看：基于台账（Handoff Ledger）的原单续查指令</summary>

```text
继续使用 $codex-antigravity-dialogue 查询刚才那条已发送请求的回执与目标对话回复。
请复用上文 Handoff Ledger 中的 Request ID、目标 conversationId 与 targetCwd 原单读取（反重力端调用 read_agent_task 时显式传入目标 cwd），严禁生成新 UUID 重新发送或切换其他路由。
```

</details>

### 场景 5：测试两边“有来有回”双向都能通

<details>
<summary>点击展开：双向闭环连通性测试指令</summary>

```text
请使用 $codex-antigravity-dialogue 执行一次授权的双向桌面连通性测试：
1. 正向发送唯一标记至目标空闲的反重力对话 [填写反重力对话标题或ID]，要求其原样返回标记并调用 agent_bridge_status 与 list_agent_tasks(target="codex")；
2. 授权反重力向本 Codex 对话 [填写本对话标题或ID] 发送且仅发送一条带反向标记的回传消息（传入本对话所属的 projectCwd 作为 cwd），发送后立即结束，不要互相等待或回发确认；
3. 请分别汇报正向关联回复、反向目标发现以及本对话实际收到的反向投递证据。
```

</details>

---

<a id="双端架构与非对称路由"></a>
## 它是怎么在后台安全传话的？

这个 Skill 采用主流 Agent Skills 的 **按需加载（Progressive Disclosure）** 设计：平时 AI 只加载薄薄一页总控规则 [`SKILL.md`](SKILL.md)，只有真的遇到派活、报错或查兼容时，才会去翻 `references/` 里的对应小册子，既省上下文又不会看花眼。

当你发起一次跨窗口派活时，后台按下面的顺序走完一次闭环：

```mermaid
sequenceDiagram
    autonumber
    actor User as 你
    participant A as 当前窗口 (如 Codex)
    participant B as 对面窗口 (如 反重力)

    User->>A: “把 trainer.py 发给‘实验审阅’窗口检查一下”
    Note over A: 第 1 步：先认门 (Stage 1)<br/>查桥接状态，按 (窗口ID + 标题 + 项目路径)<br/>锁死空闲目标，不打断忙窗口
    A->>B: 第 2 步：一单一号派过去 (Stage 2)<br/>附带唯一单号 UUID、任务范围与禁止修改边界
    Note over B: 在自己窗口内独立完成审阅<br/>回复开头标上 Reply-To: <单号>
    A->>B: 第 3 步：对号拿回信 (Stage 3)<br/>读取匹配本次单号的新回复 (不误读旧历史)
    A->>User: 按“四步实话实说”汇报结果<br/>(若对方还在忙，留一张小台账方便下次接着查)
```

<a id="四层证据阶梯"></a>
### 你在聊天里会看到的“四步实话实说汇报”（四层证据阶梯）

为了让 AI 不再满嘴跑火车，Skill 规定它汇报进度时必须按这 4 层一步步说清楚：

| 进度到哪一步了 | 底层看到了什么信号 | AI 会怎么老老实实向你汇报 |
| :--- | :--- | :--- |
| **第 1 层 · 连上了吗**<br>*(L1 · Precondition)* | 桥接服务在线、身份验证通过、能刷出窗口列表 | **“桥接已连上，看到了目标窗口”**（仅代表路通了，还没发任何消息） |
| **第 2 层 · 送到了吗**<br>*(L2 · Accepted / Delivered)* | 状态显示 `pending`、`accepted`、`delivered` 或等待超时 | **“消息已送进对方窗口，对方还在处理中”**（绝不换单号重发；会留下一张台账方便你稍后接着查） |
| **第 3 层 · 拿到新回信了吗**<br>*(L3 · Correlated Reply)* | 读到了开头带本次专属单号（`Reply-To: <UUID>`）的新回复 | **“已拿到对方针对本次任务的新回复”**（确认不是窗口里上一轮的历史旧话） |
| **第 4 层 · 活到底干完没**<br>*(L4 · Task Outcome)* | 看对方回复的具体内容是什么 | 如实分 4 种情况告诉你：`unknown`（还没出结果）、`needs input`（对方有疑问等你拍板）、`reported complete`（对方说干完了，原样转达给你）或 `failed`（执行报错） |

如果对方正在长考、这一轮还没回完，AI 会在回复末尾给你留一张像快递单一样的 **交接小台账（Handoff Ledger）**，下一轮你只要说一句“继续”，它就能无缝接上：

```text
Handoff Ledger:
- Host / Route: Antigravity -> Codex (target=codex)
- Sender / Target cwd: <verified-sender-cwd> -> <verified-target-cwd>
- Destination: <conversation-uuid> (<conversation-title>)
- Request ID: <request-uuid>
- Transport Evidence: delivered (awaiting correlated task read)
- Task Outcome: unknown
```

<details>
<summary><strong>🔧 开发者进阶：点击展开“正向 / 反向底层 MCP 工具对照表”与“跨项目路由规则”</strong></summary>

<br/>

| 步骤 | 正向：Codex 桌面端 → 反重力桌面端 | 反向：反重力桌面端 → Codex 桌面端 |
| :--- | :--- | :--- |
| **使用的 MCP 服务** | `antigravity-bridge` | `agent-bridge`（配合 Codex 端 `codex-native-relay` 接收伴侣） |
| **1. 查状态与跨项目能力** | `antigravity_bridge_status()`（无参数；`desktop.available=true` 代表能连反重力；同时返回 `desktop.crossProjectDiscovery=true`、`desktop.receiptProjectFields=true` 与 `outbound.targetCwdRequired=true` 时支持跨项目派活） | `agent_bridge_status()`（需满足 `sender.status="verified"`；返回 `codexScope="all-saved-local-projects"` 且 `targetCwdRequired=true` 时支持跨项目找 Codex 窗口） |
| **2. 找窗口与绑定目录** | `list_antigravity_conversations(surface="desktop")`（同项目窗口排最前；锁定 `(conversationId, title, targetCwd)`） | `list_agent_tasks(target="codex")`（只用 `codex`，不用 `claude`；锁定 `(conversationId, title, targetCwd)`） |
| **3. 发任务（只发一次）** | `send_to_antigravity_conversation(surface="desktop", conversationId, cwd=<targetCwd>, requestId, prompt)`（署名 `Author: Codex`） | `send_to_agent_task(target="codex", conversationId, cwd=<targetCwd>, requestId, prompt)`（英文写任务单并署名 `Author: Antigravity`） |
| **4. 拿回执与读正文** | **一步到位**：`read_antigravity_delivery(surface="desktop", requestId)` 直接返回 `reply_received` 和回复正文 | **分两步走（★ 关键区别）**：先调 `read_agent_delivery(requestId)` 确认已送达（`delivered`），再调 `read_agent_task(target="codex", conversationId, cwd=<targetCwd>)` 去窗口读正文并核对 `Reply-To: <requestId>` |

> **关于跨项目派活的判定：** 无论是原版还是带跨项目补丁的桥接服务，版本号可能都显示 `2.3.2`。Skill **绝不会只看版本号就瞎猜支持跨项目**，而是严格检查状态工具是否返回了上面的跨项目能力标志；一旦确认支持，派活和读回复时都会自动传入目标窗口自己的 `targetCwd`。

</details>

<details>
<summary><strong>📂 点击展开：仓库文件夹与文件结构说明</strong></summary>

```text
codex-antigravity-dialogue/
├── SKILL.md                             # 【总控入口】AI 最先读的 3 步传话流程与 4 层汇报规矩
├── README.md / README.en.md             # 中英文双语项目说明与快速上手指南
├── LICENSE                              # MIT 开源许可证
├── agents/
│   └── openai.yaml                      # Codex 桌面端技能卡片名称与默认提示词配置
├── references/                          # 【按需翻阅的小册子】平时不占上下文，用到哪步翻哪本
│   ├── installation.md                  # 怎么装到两边软件、需要哪些 MCP 前置条件
│   ├── bridge-quickstart.md             # 3 分钟从零装好底层 MCP Bridge 命令与配置模板
│   ├── handoffs.md                      # 派活前核对哪 5 件事、标准任务单模板、超时台账格式
│   ├── diagnostics.md                   # 遇到报错码怎么查、怎么用 doctor.py 体检
│   └── compatibility.md                 # 哪些场景已真机实测、底层工具参数要求
├── scripts/
│   ├── install_skill.py                 # 【一键安装】一行命令同步安装到 Codex + 反重力并预检配置
│   ├── doctor.py                        # 【随包自带】零联网、自动打码的本地配置与回执体检脚本
│   └── package.py                       # 【打包脚本】一键生成干净的 dist/*.zip 安装包
├── assets/
│   └── architecture.svg                 # 页面上方的可视化工作流架构图
├── evals/
│   └── scenarios.json                   # 12 个典型防翻车测试场景（Mock 评估输入集）
└── tests/
    ├── test_doctor.py                   # 体检脚本单元测试（验证不联网、不泄密、诊断码准确）
    ├── test_install_skill.py            # 双端安装器与零污染预检单元测试
    └── test_package.py                  # 打包白名单、Markdown 链接锚点与隐私脱敏测试
```

</details>

---

<a id="零联网只读诊断"></a>
## 连不上怎么办？本地一键体检（`scripts/doctor.py`）

遇到“找不到桥接工具”“发不出去”或“不知道反向通道开没开”时，不用把配置文件发给别人看。仓库自带了一个用 **Python 3.11+ 纯标准库**写成的本地体检小工具 [`scripts/doctor.py`](scripts/doctor.py)：

- **绝对安全**：不联网、不启动后台程序、不乱发测试消息、绝对不改动你的任何配置文件。
- **自动给隐私打码**：体检报告会自动抹掉你电脑上的私人文件夹路径、环境变量、密钥 Token 和聊天内容，只告诉你标准诊断码（比如“缺哪个模块”“目标项目路径没传对”）。

在仓库目录下打开终端就能直接跑（把尖括号换成你电脑上的实际文件路径）：

```powershell
# 1. 检查 Codex 端的 config.toml 配置文件和桥接入口在不在
python scripts/doctor.py --host codex --config "<active-codex-config.toml>"

# 2. 检查反重力端的 mcp_config.json 配置文件和桥接入口在不在
python scripts/doctor.py --host antigravity --config "<active-antigravity-mcp_config.json>"

# 3. 离线检查已导出的状态 JSON（看看正反向通道和跨项目功能开没开）
python scripts/doctor.py --host codex --status "<status.json>" --relay-status "<relay-status.json>"

# 4. 检查某张回执 JSON 跟你的任务单号对不对得上、卡在哪一步了
python scripts/doctor.py --host codex --delivery "<receipt.json>" --request-id "<original-request-id>"
```

返回值也很直观：`0` 代表检查跑完（里面可能会标出待确认的 `unknown` 项）；`1` 代表抓到了明确的阻塞问题（`overall="blocked"`）；`2` 代表传入的文件路径不对或格式损坏。常见报错怎么修可以直接查 [故障排查指南](references/diagnostics.md)。

---

<a id="兼容范围与验证矩阵"></a>
## 哪些功能已经过真机实测？（版本与验证边界）

我们坚持“**测过什么就说什么，没测过的不吹牛**”。以下是目前各项能力的真机验证状态与使用边界（详见 [兼容与证据说明](references/compatibility.md)）：

| 功能场景 / 测试项 | 适用条件 | 当前真实状态与边界说明 |
| :--- | :--- | :--- |
| **1. 同一个项目内的双向对话**<br>*(Codex ↔ 反重力)* | 两边窗口打开的是同一个项目文件夹（`sender.cwd == targetCwd`） | ✅ **已真机实测通过（2026-11-16，Windows）**：基于本地兼容修正的 `bridge 2.3.2` 完成正向派活回复与反向回传 |
| **2. 跨不同项目的正向派活**<br>*(Codex → 反重力)* | 本地带跨项目补丁的 `bridge 2.3.2`（开启 `crossProjectDiscovery` 等标志） | ✅ **已真机实测通过（2026-11-17，Windows）**：Codex 能发现其他项目的反重力窗口、带上目标目录发任务并拿回关联回复 |
| **3. 跨不同项目的反向派活**<br>*(反重力 → Codex)* | 本地带跨项目补丁的 `bridge 2.3.2`（开启 `codexScope="all-saved-local-projects"`） | ✅ **已在本机 Windows 实测完整往返（2026-12-06）**：发送端记录了跨项目派发、核验投递回执并通过 `read_agent_task` 取回带 `Reply-To` 单号的新回复 |
| **4. 原版或第三方兼容衍生版桥接** | 原版 `codex-mcp-bridge` 或遵循相同 MCP 接口契约的 MIT 衍生版 | ℹ️ 原版未开启跨项目标志时仅限**同一项目文件夹内**互发；其他实现仅代表接口匹配，是否跨端可用以目标环境真机验证为准（分发衍生代码请保留上游 MIT 版权声明） |
| **5. 仓库自带的 37 项自动化测试**<br>*([`tests/test_doctor.py`](tests/test_doctor.py) · [`tests/test_install_skill.py`](tests/test_install_skill.py) · [`tests/test_package.py`](tests/test_package.py))* | 本地 `unittest` 及 GitHub Actions（Windows/Linux · Python 3.11/3.13） | ✅ **每次提交自动运行**：测试 `doctor.py` 体检逻辑、`install_skill.py` 双端安装器（严格区分 `inspected` 与 `incomplete`）、禁联网/防泄密保护、打包白名单、文档链接与隐私扫描 |
| **6. 12 个防翻车场景评估集**<br>*([`evals/scenarios.json`](evals/scenarios.json))* | 涵盖只读检查、超时续查、忙窗口保护、跨项目派活、防死循环等 12 个考题 | 📋 **仅作为测试题库与评分标准**（供配合 Mock 工具测试模型表现，请勿直接拿去发给正在干活的生产窗口） |

如果你想在本地跑一遍全部单元测试或重新打包，只需两行命令：

```powershell
python -m unittest discover -s tests -v
python scripts/package.py
```

---

## 文档导航与致谢

| 想看什么内容 | 点这里直达 | 里面写了什么 |
| :--- | :--- | :--- |
| **AI 总控规则** | [`SKILL.md`](SKILL.md) | 每次派活必走的 3 步流程（`Preflight → Dispatch → Correlate`）与 4 层实话实说汇报规矩 |
| **3 分钟配通 Bridge** | [`references/bridge-quickstart.md`](references/bridge-quickstart.md) | 从零安装注册 `@minhspark/codex-mcp-bridge` 命令、双端配置模板与一键预检 |
| **怎么安装到双端** | [`references/installation.md`](references/installation.md) | Codex 与反重力的技能目录规则、底层 MCP 桥接服务要求 |
| **标准任务单与台账模板** | [`references/handoffs.md`](references/handoffs.md) | 派活前必查的 5 件事、带 `Reply-To` 的任务单格式、超时记账模板 |
| **报错排查字典** | [`references/diagnostics.md`](references/diagnostics.md) | 常见错误码是什么意思、怎么用 `scripts/doctor.py` 一键体检 |
| **版本兼容与工具参数** | [`references/compatibility.md`](references/compatibility.md) | 同项目/跨项目能力标志怎么看、两边必需的 MCP 工具参数表 |

**设计致谢：** 本项目的工作流组织思路借鉴了 [Agent Relay skills](https://github.com/AgentWorkforce/skills)（会话发现与交接设计）与 [Anthropic skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator)（按需加载与场景评估设计），底层对接 [Codex MCP Bridge](https://github.com/buidangminh23/codex-mcp-bridge)（需独立安装）。本仓库不包含任何第三方运行代码。

---

<div align="center">

**[MIT License](LICENSE)** · Copyright (c) 2026 [henkuaia](https://github.com/henkuaia)<br/>
<sub>本仓库及随附发布包采用 MIT 许可证；底层桥接服务与桌面软件遵循其各自许可协议。</sub>

</div>
