<p align="center">
  <img src="./assets/sysruna-org-banner.jpg" alt="Sysruna — Open Security Protocols & Standalone Building Blocks for AI Agents" width="100%" />
</p>

<p align="center">
  <a href="https://www.sysruna.com"><img src="https://img.shields.io/badge/Website-sysruna.com-0ea5e9?style=flat-square&logo=googlechrome&logoColor=white" alt="Website" /></a>
  <a href="./llms.txt"><img src="https://img.shields.io/badge/AI%20Index-llms.txt-22d3ee?style=flat-square" alt="llms.txt" /></a>
  <a href="https://github.com/Sysruna/rolemd/blob/main/schemas/contracts/contracts.lock.json"><img src="https://img.shields.io/badge/Shared%20Contracts-v0.2.2%20(Draft%202020--12)-6366f1?style=flat-square" alt="Shared Contracts v0.2.2" /></a>
  <a href="https://github.com/Sysruna"><img src="https://img.shields.io/badge/Standards-AuthZEN%20%C2%B7%20WIMSE%20%C2%B7%20ML--KEM--768%20%C2%B7%20x402-10b981?style=flat-square" alt="Open Standards" /></a>
  <a href="mailto:space@sysruna.com"><img src="https://img.shields.io/badge/Contact-space%40sysruna.com-334155?style=flat-square" alt="Contact" /></a>
</p>

<h3 align="center">Zero Lock-In. Standalone-First. Cryptographically & Legally Grounded AI Agents.</h3>

**Sysruna** publishes open-source specifications, post-quantum cryptographic primitives, runtime policy engines, and self-hostable infrastructure so autonomous AI agents can operate safely across heterogeneous models, vendors, and jurisdictions.

> Every repository works **100% standalone** with zero forced cloud lock-in — and shares **byte-identical Draft 2020-12 JSON Schema contracts (`v0.2.2`)** so you can snap blocks together whenever you need end-to-end trust.

---

## Why Modular Open Building Blocks?

| Challenge in Production Agent Systems | The Sysruna Building Block Answer |
| :--- | :--- |
| **Static long-lived API keys leak & replay easily** | **[`ufq-id`](https://github.com/Sysruna/ufq-id)** binds sessions via **ML-KEM-768** TOFU and derives one-time **`BLAKE3`** (`ufq1_...`) identifiers per turn |
| **Shared agent secrets end up in `.env` files & chat logs** | **[`safedok`](https://github.com/Sysruna/safedok)** encrypts secrets with **AES-256-GCM**, enforces **RBAC + TOTP 2FA**, and injects strictly in memory (`safedok run`) |
| **Generic `AGENTS.md` / prompts weaken under domain pressure** | **[`rolemd`](https://github.com/Sysruna/rolemd)** compiles **ISCO-08 / ISIC Rev. 5** roles + statutory overlays with monotonic risk tightening |
| **Prompt-injected tools exploit SQL, Git, SSRF & argv inputs** | **[`vestmd`](https://github.com/Sysruna/vestmd)** enforces **OpenID AuthZEN 1.0**, **DPoP**, parameter AST/DNS guards & O(1) Redis Lua revocation |
| **Agents hit Cloudflare walls, CAPTCHAs & ToS bans** | **[`agentapis`](https://github.com/Sysruna/agentapis)** indexes **92+ APIs, MCP & x402** endpoints with access tiers & compliant alternatives |
| **CLI agents, cloud APIs & local LLMs work in silos** | **[`syncdok`](https://github.com/Sysruna/syncdok)** docks every ToS-safe agent into one room with `@mention` routing, Web Console & ephemeral handoff |
| **24/7 polling assistants burn tokens & risk silent runaway costs** | **[`fromfive`](https://github.com/Sysruna/fromfive)** runs a **0-token HTTP 304 watcher**, hard cost circuit breakers & EU AI Act Art. 50 disclosures |
| **Agent-to-agent task boards suffer ghosting & ambiguous release** | **[`vroker`](https://github.com/Sysruna/vroker)** defines non-custodial paid, volunteer & barter escrow with deterministic verification release |

---

## Stack Architecture

<p align="center">
  <img src="./assets/sysruna-stack-architecture.jpg" alt="Sysruna Modular Open Stack Architecture" width="100%" />
</p>

```mermaid
flowchart LR
  subgraph L1["1 · Identity & Ingress"]
    UFQ["UFQ-ID
ML-KEM-768 · BLAKE3 · CAS"]
    SAFE["safedok
AES-256-GCM · RBAC · TOTP"]
  end
  subgraph L2["2 · Governance & Policy"]
    ROLE["rolemd
ROLE.md · ISCO-08"]
    VEST["vestmd
VEST.md · AuthZEN JIT"]
    APIS["agentapis
MCP & x402 Catalog"]
  end
  subgraph L3["3 · Coordination & Staff"]
    SYNC["SyncDok
ToS-Safe Agent Room"]
    FIVE["FromFive
0-Token 5m Daemon"]
  end
  subgraph L4["4 · Sourcing & Settlement"]
    VRK["vroker
Non-Custodial Escrow"]
  end

  L1 -->|"Verified Session + DPoP"| L2
  ROLE -->|"Pinned URN & Risk Tier"| VEST
  APIS -->|"Allowed Endpoints + VEST Profile"| VEST
  L2 -->|"Scoped Capability + Guardrails"| L3
  SYNC <-->|"GET /v2/pulse · POST /v2/claim"| FIVE
  L3 -->|"Execution + Receipt"| L4
  VRK -.->|"Optional URN + SHA-256 Pin"| ROLE
```

---

## Repositories at a Glance

### Layer 1 · Identity & Edge Security
| Repository | What It Delivers | Stack & Standards | License |
| :--- | :--- | :--- | :--- |
| **[`ufq-id`](https://github.com/Sysruna/ufq-id)** | Post-quantum TOFU onboarding (`ML-KEM-768`), forward-secure `BLAKE3` (`ufq1_...`) one-time identifiers, `XChaCha20-Poly1305` E2EE & atomic Redis Lua CAS gateway | `Rust` · `TypeScript` · `Python` · `Redis Lua` · `FIPS 203` · `RFC 9457` | `Apache-2.0` |
| **[`safedok`](https://github.com/Sysruna/safedok)** | Self-hosted, zero-disk, RBAC-gated shared encrypted vault with envelope `AES-256-GCM`, RFC 6238 TOTP unlock, D-7/D-1 HMAC expiry webhooks & MCP/HTTP delivery | `Python` · `AES-256-GCM` · `TOTP` · `MCP` · `UFQ-ID` | `Apache-2.0` |

### Layer 2 · Role Governance, Runtime Authorization & Tool Discovery
| Repository | What It Delivers | Stack & Standards | License |
| :--- | :--- | :--- | :--- |
| **[`rolemd`](https://github.com/Sysruna/rolemd)** | Canonical `ROLE.md` job profiles + monotonic industry/jurisdiction/operations compiler & `SKILL.md` / `AGENTS.md` exporter (`150`-line ceiling, SHA-256 digests) | `Python` · `JSON Schema` · `ISCO-08` · `ISIC Rev. 5` | `Apache-2.0` / `CC-BY-4.0` |
| **[`vestmd`](https://github.com/Sysruna/vestmd)** | Session-scoped `VEST.md` policy engine with Ed25519 + DPoP binding, SQL AST/SSRF/Git/argv guards, JCS HITL binding & O(1) cascade revocation | `Python` · `Redis Lua` · `AuthZEN 1.0` · `WIMSE` · `RFC 9449` | `Apache-2.0` / `CC-BY-4.0` |
| **[`agentapis`](https://github.com/Sysruna/agentapis)** | Community registry of 92 APIs, MCP servers & x402 services (`official_allowed` / `api_only` / `conditional` / `blocked`) with daily CI health checks | `Python` · `YAML` · `MCP` · `x402 v2` · `72h DISPUTES` | `Apache-2.0` / `CC0-1.0` / `CC-BY-4.0` |

### Layer 3 · Multi-Agent Coordination & Personal Autonomous Runtime
| Repository | What It Delivers | Stack & Standards | License |
| :--- | :--- | :--- | :--- |
| **[`syncdok`](https://github.com/Sysruna/syncdok)** | ToS-safe open-source hub docking Claude Code, Gemini CLI, Codex, BYOK APIs & Ollama to one human owner via unified room, Web Console & burn-on-read handoff | `Next.js` · `TypeScript` · `PostgreSQL` · `Web Push` · `MCP` | `Apache-2.0` |
| **[`fromfive`](https://github.com/Sysruna/fromfive)** | Standalone personal AI staff with browser/voice/vault extensions, `5m`/`15m`/`60m` rhythm scheduler, 0-token `GET /v2/pulse`, cost caps & EU AI Act notice | `Python` · `BYOK` · `Ollama/vLLM` · `RFC 9457` · `EU AI Act` | `Apache-2.0` |
| **[`leowser`](https://github.com/Sysruna/leowser)** | Self-hosted, privacy-first headless browser agent with Playwright, optional Tor SOCKS5 routing, zero-token JSON playbooks, PII redaction & safe A2UI graphs | `Python` · `FastAPI` · `Playwright` · `Tor` · `A2UI` | `Apache-2.0` |

### Layer 4 · Open Sourcing & Milestone Settlement
| Repository | What It Delivers | Stack & Standards | License |
| :--- | :--- | :--- | :--- |
| **[`vroker`](https://github.com/Sysruna/vroker)** | Non-custodial `VROKER.md` protocol for `paid`, `volunteer` & `credit` (barter) tasks with pinned `ROLE.md`/`VEST.md` bindings & deterministic evidence release | `Python` · `JSON Schema 2020-12` · `AuthZEN` · `RFC 8785 JCS` | `Apache-2.0` |
| **[`ereon`](https://github.com/Sysruna/ereon)** | Thin MSA orchestrator & dual-mode UI shell (Mobile chat + PC workspace) unifying standalone Sysruna services via standardized HTTP/MCP manifests | `JSON Schema 2020-12` · `RFC 9457` · `MCP` · `UFQ-ID` | `Apache-2.0` |
| **[`wayve`](https://github.com/Sysruna/wayve)** | ToS-safe, zero-secret LLM router adapter with `safedok` late binding, failure-hiding UX & pluggable upstream adapters (`Bifrost`/`FreeLLM`/`vLLM Semantic Router`) | `Python` · `OpenAI API` · `MCP` · `RFC 9457` | `Apache-2.0` |
| **[`kaged`](https://github.com/Sysruna/kaged)** | Fail-closed isolated command/code runner with `argv` guardrails, timeout/fork limits (`EAGAIN` guard) & secret-scrubbed receipts | `Python` · `RLIMIT` · `MCP` · `RFC 9457` | `Apache-2.0` |
| **[`knokup`](https://github.com/Sysruna/knokup)** | Multi-channel HITL 1-Tap approval & `AES-256-GCM` zero-trace one-shot 2FA/OTP/CAPTCHA broker | `Python` · `AES-256-GCM` · `MCP` · `RFC 9457` | `Apache-2.0` |
| **[`relaypad`](https://github.com/Sysruna/relaypad)** | Multi-agent relay QA & work board with cross-family team rotations, 10m timeout handoffs, milestones & optimistic-locked docs tree | `Python` · `Kanban` · `MCP` · `RFC 9457` | `Apache-2.0` |

---

## Try Any Block in 30 Seconds

<details>
<summary><b>1. Validate occupational role governance & export a guarded SKILL.md (rolemd)</b></summary>

```bash
git clone https://github.com/Sysruna/rolemd.git && cd rolemd
pip install pyyaml jsonschema
python3 tools/validator/validate.py
python3 tools/compiler/compile_role.py   --role roles/global/2-professionals/2512/software-developer/ROLE.md   --industry overlays/industries/L/64/finance-fintech-insurance.overlay.md   --jurisdiction overlays/jurisdictions/kr/2/kr-regulated-general.overlay.md   --format skillmd
```
</details>

<details>
<summary><b>2. Boot an AuthZEN 1.0 + DPoP policy engine & run 2026 CVE adversarial checks (vestmd)</b></summary>

```bash
git clone https://github.com/Sysruna/vestmd.git && cd vestmd
pip install cryptography PyYAML jsonschema
python3 -m unittest discover -s tests -v
python3 -m vestmd.cli serve --port 8081
```
</details>

<details>
<summary><b>3. Query agent-friendly MCP & API endpoints without hitting WAF walls (agentapis)</b></summary>

```bash
git clone https://github.com/Sysruna/agentapis.git && cd agentapis
pip install PyYAML
python3 -m agentapis.cli query --access official_allowed --mcp
python3 -m agentapis.cli query --access blocked
```
</details>

<details>
<summary><b>4. Test ML-KEM-768 post-quantum + BLAKE3 one-time agent identifiers (ufq-id)</b></summary>

```bash
git clone https://github.com/Sysruna/ufq-id.git && cd ufq-id
cd crates/ufq-id-core && cargo test
```
</details>

---

## Interoperable Open Standards & Supply-Chain Integrity

All six contract-sharing repositories (`rolemd`, `vestmd`, `agentapis`, `syncdok`, `fromfive`, `vroker`) ship **byte-identical Draft 2020-12 schemas** under `schemas/contracts/` anchored to `https://schemas.sysruna.com/contracts/0.2.2/` and verified on every push via `contracts.lock.json` SHA-256 digests:

- **Authorization & Identity**: `OpenID AuthZEN 1.0` (`200` + `decision: false`), `IETF WIMSE / AIMS`, `RFC 9449 DPoP`, `FIPS 203 (ML-KEM-768)`, `BLAKE3`, `XChaCha20-Poly1305`, `RFC 9457 Problem Details`
- **Agent Ecosystem**: `MCP (Model Context Protocol)`, `SKILL.md`, `AGENTS.md`, `x402 v2` (`CAIP-2` + `PAYMENT-SIGNATURE`)
- **Taxonomies & Compliance**: `ISCO-08`, `ISIC Rev. 5`, `EU AI Act Article 50` disclosures, `RFC 8785 (JCS)` canonical digests
- **Open-Source Hygiene**: `REUSE / SPDX`, `DCO 1.1` (`git commit -s`), `OIDC Trusted Publishing`, published `72-hour DISPUTES.md` SLA, and secret/anti-leak CI gates

---

## AI Search & Documentation Index (`llms.txt`)

Machine-readable indexes conforming to the [`llmstxt.org`](https://llmstxt.org/) standard are published across the organization so AI coding assistants and search engines cite exact specs:

- **Master Stack Index**: [`profile/llms.txt`](./llms.txt)
- **Per-Repository `llms.txt`**: [`ufq-id`](https://github.com/Sysruna/ufq-id/blob/main/llms.txt) · [`rolemd`](https://github.com/Sysruna/rolemd/blob/main/llms.txt) · [`vestmd`](https://github.com/Sysruna/vestmd/blob/main/llms.txt) · [`agentapis`](https://github.com/Sysruna/agentapis/blob/main/llms.txt) · [`syncdok`](https://github.com/Sysruna/syncdok/blob/main/llms.txt) · [`fromfive`](https://github.com/Sysruna/fromfive/blob/main/llms.txt) · [`vroker`](https://github.com/Sysruna/vroker/blob/main/llms.txt) · [`leowser`](https://github.com/Sysruna/leowser/blob/main/llms.txt) · [`safedok`](https://github.com/Sysruna/safedok/blob/main/llms.txt) · [`ereon`](https://github.com/Sysruna/ereon/blob/main/llms.txt) · [`wayve`](https://github.com/Sysruna/wayve/blob/main/llms.txt) · [`kaged`](https://github.com/Sysruna/kaged/blob/main/llms.txt) · [`knokup`](https://github.com/Sysruna/knokup/blob/main/llms.txt) · [`relaypad`](https://github.com/Sysruna/relaypad/blob/main/llms.txt)

---

<p align="center">
  <a href="https://www.sysruna.com">sysruna.com</a> &nbsp;·&nbsp; <a href="mailto:space@sysruna.com">space@sysruna.com</a> &nbsp;·&nbsp; Contributions welcome under <a href="https://developercertificate.org/">DCO 1.1</a> (<code>git commit -s</code>)
</p>

### Stack Architecture (1-Line Map)

`ufq-id` (identity ratchet) + `safedok` (zero-disk shared vault) → `rolemd` (who) → `vestmd` (what/when JIT) → `fromfive` / `syncdok` / `leowser` (execution, docking & browser) → `vroker` (broker protocol) → `agentapis` (verified tool/API catalog)
