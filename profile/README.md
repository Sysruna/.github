<p align="center">
  <img src="./assets/sysruna-org-banner.jpg" alt="Sysruna — Agent-Native Control Plane & Standalone Open Building Blocks" width="100%" />
</p>

<p align="center">
  <a href="https://www.sysruna.com"><img src="https://img.shields.io/badge/Website-sysruna.com-0ea5e9?style=flat-square&logo=googlechrome&logoColor=white" alt="Website" /></a>
  <a href="./llms.txt"><img src="https://img.shields.io/badge/AI%20Index-llms.txt-22d3ee?style=flat-square" alt="llms.txt" /></a>
  <a href="./llms-full.txt"><img src="https://img.shields.io/badge/Full%20Context-llms--full.txt-0284c7?style=flat-square" alt="llms-full.txt" /></a>
  <a href="https://securityscorecards.dev/viewer/?uri=github.com/Sysruna/ereon"><img src="https://api.securityscorecards.dev/projects/github.com/Sysruna/ereon/badge?style=flat-square" alt="OpenSSF Scorecard" /></a>
  <a href="https://github.com/Sysruna/rolemd/blob/main/schemas/contracts/contracts.lock.json"><img src="https://img.shields.io/badge/Shared%20Contracts-v0.2.2%20%C2%B7%20Wire%20v0.3.0-6366f1?style=flat-square" alt="Shared Contracts v0.2.2 / Wire v0.3.0" /></a>
  <a href="https://github.com/Sysruna"><img src="https://img.shields.io/badge/Protocols-MCP%202026--07--28%20%C2%B7%20A2A%201.0.1%20%C2%B7%20AuthZEN%201.0%20%C2%B7%20Poppy%201.0-10b981?style=flat-square" alt="Open Protocols" /></a>
  <a href="mailto:space@sysruna.com"><img src="https://img.shields.io/badge/Contact-space%40sysruna.com-334155?style=flat-square" alt="Contact" /></a>
</p>

<h3 align="center">Agent-Native Control Plane. Zero Lock-In. Standalone-First.</h3>

**Sysruna** publishes **31 Apache-2.0 open-source building blocks** across identity, vaulting, governance, tool discovery, bi-temporal memory, LLM policy routing, isolated execution, compliant voice/SIP, HITL approvals, fault-isolated MSA orchestration, and non-custodial settlement.

> Every repository runs **100% standalone** and shares **byte-identical Draft 2020-12 JSON Schema contracts (`v0.2.2` base / `v0.3.0` wire)**, stateless **MCP `2026-07-28`** discovery (`/.well-known/oauth-protected-resource` + `server/discover`), and RFC 9457 `problem.schema.json` typed errors (`retryable`, `trace_id`).

---

## 5-Layer Architecture

```mermaid
flowchart LR
  subgraph L1["1 · Identity & Secrets"]
    UFQ["ufq-id\nML-KEM-768 · BLAKE3"]
    SAFE["safedok\nAES-256-GCM · TOTP"]
    SIG["sigpass\nPoppy 1.0 · A2A 1.0.1"]
  end
  subgraph L2["2 · Governance & Discovery"]
    ROLE["rolemd\nROLE.md · ISCO-08"]
    VEST["vestmd\nAuthZEN 1.0 · DPoP"]
    APIS["agentapis\nToS-Verified Registry"]
    SKIM["toolskim\nBM25+Vec RRF · Pin Guard"]
    GORI["gorigate\nFail-Closed · Forensic Hold"]
    SPAN["spanproof\nTrace Eval · Pass@k"]
    SEED["seednow\nGrants & Credits · EN/KO"]
    FACT["factscan\nCitation DAG · Evidence"]
  end
  subgraph L3["3 · Memory & Routing"]
    MEM["memseal\nPII Gate · Bi-Temporal"]
    WAY["wayve\nSAAR Affinity · Cost Shim"]
    FIVE["fromfive\n0-Token 5m Daemon"]
    FOLK["folkdex\nKinship FSM · KASI Lunar"]
  end
  subgraph L4["4 · Execution, Voice & HITL"]
    KAG["kaged\ngVisor · JCS Receipts"]
    LEO["leowser\nPlaywright · A2UI"]
    SIP["clearsip\nLiveKit / Pipecat · 010 Block"]
    KNK["knokup\n1-Tap HITL · OTP"]
    BRF["brefin\nAlert Dedup · Zero-Leak"]
    CELL["cellvane\nWeather & Telemetry"]
    SIFT["siftdex\nCrawl → Markdown"]
    KEYH["keyhelm\nKVM/VNC · Fenced Lease"]
    TILT["tiltmo\nKooima 3D · RAM Privacy"]
  end
  subgraph L5["5 · Orchestration & Settlement"]
    ERE["ereon\nCircuit Breakers · AG-UI"]
    SYNC["syncdok\nAgent Room · Handoff"]
    REL["relaypad\nRelay QA · Docs Tree"]
    VRK["vroker\nNon-Custodial Escrow"]
    MIME["mimeroom\nAvatar · Visemes"]
    POD["podtap\nApp Intents · Commerce"]
    ASK["askbay\nZero-DB Issue Intake"]
  end

  L1 --> L2 --> L3 --> L4 --> L5
```

---

## All 31 Repositories at a Glance (`Apache-2.0`)

### Layer 1 · Identity, Delegation & Secrets
| Repository | Summary | Standards & Stack |
| :--- | :--- | :--- |
| **[`ufq-id`](https://github.com/Sysruna/ufq-id)** | Post-quantum TOFU (`ML-KEM-768`), forward-secure `BLAKE3` rotating one-time IDs, `/v1/resync` & Redis Lua CAS | `Rust` · `TS` · `Python` · `FIPS 203` |
| **[`safedok`](https://github.com/Sysruna/safedok)** | Zero-disk, RBAC-gated shared encrypted vault (`AES-256-GCM`), TOTP 2FA unlock, D-7/D-1 webhooks & `safedok run` | `Python` · `MCP 2026-07-28` · `RFC 9457` |
| **[`sigpass`](https://github.com/Sysruna/sigpass)** | Poppy `1.0` pairwise unlinkable session (`pp_*`), A2A `v1.0.1` JWS Agent Card signer/verifier & OAuth 2.1 PKCE/RFC 8707 bridge | `Python` · `Ed25519` · `A2A` · `Poppy` |

### Layer 2 · Governance, Authorization & Tool Discovery
| Repository | Summary | Standards & Stack |
| :--- | :--- | :--- |
| **[`rolemd`](https://github.com/Sysruna/rolemd)** | Portable `ROLE.md` job profiles (`ISCO-08` / `ISIC Rev. 5`) with monotonic compliance compiler | `Python` · `YAML` · `SKILL.md` |
| **[`vestmd`](https://github.com/Sysruna/vestmd)** | JIT least-privilege engine, OpenID AuthZEN 1.0 discovery/batch PDP, RFC 9449 DPoP & cascade revocation | `Python` · `AuthZEN 1.0` · `Redis Lua` |
| **[`agentapis`](https://github.com/Sysruna/agentapis)** | Machine-readable registry of 108 ToS-verified APIs, MCP servers & x402 v2 endpoints | `Python` · `YAML` · `x402 v2` |
| **[`toolskim`](https://github.com/Sysruna/toolskim)** | Hybrid BM25 + multilingual vector + RRF (`k=60`) Tool RAG (`>=80%` compression), allow-list filter, rug-pull schema-pin verifier & 100-line slicer | `Python` · `BM25/RRF` · `MCP 2026-07-28` |
| **[`gorigate`](https://github.com/Sysruna/gorigate)** | Dual-plane provenance-grounded runtime security & non-destructive forensic containment sidecar (~195 MB RSS, Fail-Closed OWASP ACS, `checkpoint_only`, `L0` `dry_run` default) | `Rust` · `OCSF/OTel` · `MCP 2026-07-28` |
| **[`spanproof`](https://github.com/Sysruna/spanproof)** | Agent trace ingestion, trajectory audit, citation proof & `pass@k` regression gating | `Python` · `MCP 2026-07-28` · `RFC 9457` |
| **[`seednow`](https://github.com/Sysruna/seednow)** | Clean-room global & Korean startup grants, credits, accelerators & visas aggregator (Active-Only, Fail-Closed, EN/KO live at `seednow.sysruna.com`) | `Python` · `SQLite FTS5` · `EN/KO` |
| **[`factscan`](https://github.com/Sysruna/factscan)** | Provenance-first news & media evidence contracts, citation DAG & KR/US Tier-0/1 source packs (Stage-1 incubating in `siftdex`) | `Python` · `JSON Schema` |

### Layer 3 · Memory, Routing & Rhythm Runtime
| Repository | Summary | Standards & Stack |
| :--- | :--- | :--- |
| **[`memseal`](https://github.com/Sysruna/memseal)** | Korean-native, pre-memory PII-gated, bi-temporal memory engine with `factKey` superseding, `<500`-token Core Memory & revocation receipts | `Python` · `SQLite WAL` · `MCP 2026-07-28` |
| **[`wayve`](https://github.com/Sysruna/wayve)** | ToS-safe, zero-secret LLM policy, SAAR sticky KV cache-affinity & cost shim (`Bifrost` / `vLLM Semantic Router` / `agentgateway` / BYOK / Local) | `Python` · `OpenAI API` · `MCP 2026-07-28` |
| **[`fromfive`](https://github.com/Sysruna/fromfive)** | Standalone 0-token 5-minute watch daemon, 2-error & cost circuit breakers, KR/EU AI disclosure & durable queue hook | `Python` · `KR/EU AI Act` · `RFC 9457` |
| **[`folkdex`](https://github.com/Sysruna/folkdex)** | Local-first personal identity, Korean Civil Act kinship FSM, 321B KASI lunar calendar (1900–2050) & crypto-shredding CRM MCP | `Python 3.12` · `MCP 2026-07-28` |

### Layer 4 · Isolated Execution, Browser, Voice/SIP & HITL
| Repository | Summary | Standards & Stack |
| :--- | :--- | :--- |
| **[`kaged`](https://github.com/Sysruna/kaged)** | Fail-closed isolated `argv` command runner with `gVisor (runsc)` profile, fork/timeout caps & RFC 8785 JCS `v0.2.2` receipt chains | `Python` · `RLIMIT` · `MCP 2026-07-28` |
| **[`leowser`](https://github.com/Sysruna/leowser)** | Self-hosted privacy-first browser agent with `gVisor` profile, Playwright, optional Tor, zero-token playbooks & safe A2UI | `Python` · `Playwright` · `A2UI` |
| **[`clearsip`](https://github.com/Sysruna/clearsip)** | Compliant voice/SIP control bridge (`livekit-v1.8` \| `pipecat-ws`) — `010` anti-spoofing, AI disclosure barge-in lock, DTMF scrub & HITL pause | `Python` · `SIP` · `MCP 2026-07-28` |
| **[`knokup`](https://github.com/Sysruna/knokup)** | Multi-channel 1-Tap HITL approval, `AES-256-GCM` zero-trace OTP/2FA/CAPTCHA & RFC-001 share approval (`v0.3.0`) | `Python` · `AES-256-GCM` · `MCP 2026-07-28` |
| **[`brefin`](https://github.com/Sysruna/brefin)** | One-way alert ingestion (RSS, webhook, SMTP, Telegram, Web Push), SHA-256 dedup, quiet hours & zero-leak share notices (`v0.3.0`) | `Python` · `FastAPI` · `MCP 2026-07-28` |
| **[`cellvane`](https://github.com/Sysruna/cellvane)** | Grid-level spatiotemporal weather forecast, geocoding, routing & location audit indexing | `Python` · `MCP 2026-07-28` · `RFC 9457` |
| **[`siftdex`](https://github.com/Sysruna/siftdex)** | Structured web crawl extraction & clean Markdown indexing pipeline | `Python` · `MCP 2026-07-28` · `RFC 9457` |
| **[`keyhelm`](https://github.com/Sysruna/keyhelm)** | Zero-dependency KVM/VNC session broker with fenced input leases, human takeover & stateless MCP | `Node.js 22` · `Zero-Dep` · `MCP 2026-07-28` |
| **[`tiltmo`](https://github.com/Sysruna/tiltmo)** | Head-coupled Kooima (2008) off-axis 3D spatial viewport & transparent display runtime with RAM-only privacy & KR legal guardrails | `TypeScript` · `Three.js r187` |

### Layer 5 · Fault-Isolated Orchestration, Collaboration & Settlement
| Repository | Summary | Standards & Stack |
| :--- | :--- | :--- |
| **[`ereon`](https://github.com/Sysruna/ereon)** | Thin MSA orchestrator (`v1.3.0`) with 4-stage modular themes with per-service 3-state circuit breakers, bulkheads, idempotency cache, graceful degradation & 6-stage AG-UI SSE loop | `Python` · `AG-UI SSE` · `RFC 9457` |
| **[`syncdok`](https://github.com/Sysruna/syncdok)** | ToS-safe multi-agent docking hub uniting CLI/MCP/BYOK/local agents with `@mention` room & burn-on-read handoff | `Next.js` · `PostgreSQL` · `MCP` |
| **[`relaypad`](https://github.com/Sysruna/relaypad)** | Multi-agent relay QA & work board with cross-family team rotations, 10m timeout handoffs, milestones & optimistic-locked docs tree | `Python` · `MCP 2026-07-28` · `RFC 9457` |
| **[`vroker`](https://github.com/Sysruna/vroker)** | Non-custodial `VROKER.md` protocol for `paid`, `volunteer` & `credit` tasks with deterministic evidence release | `Python` · `JSON Schema 2020-12` |
| **[`mimeroom`](https://github.com/Sysruna/mimeroom)** | Lightweight avatar stage, viseme timeline generator & session presence cue coordinator | `Python` · `MCP 2026-07-28` · `RFC 9457` |
| **[`podtap`](https://github.com/Sysruna/podtap)** | App runtime intent gateway & stateless commerce action scaffold with manifest validation | `Python` · `MCP 2026-07-28` · `RFC 9457` |
| **[`askbay`](https://github.com/Sysruna/askbay)** | Zero-DB multi-repo GitHub issue intake portal on Cloudflare Workers + PKCS#8 App + Turnstile + Standard Webhooks 1.0 + 6-rule agent sanitizer | `TypeScript` · `Workers` |


## Benchmarking & Open-Source Hygiene

- **OSS Benchmarking Log**: [`docs/OSS_BENCHMARKS.md`](https://github.com/Sysruna/.github/blob/main/docs/OSS_BENCHMARKS.md)
- **AI Search & Index**: [`llms.txt`](./llms.txt) · [`llms-full.txt`](./llms-full.txt) · [`README.ko.md`](../README.ko.md)
- **Shared Contracts (`v0.2.2` base / `v0.3.0` wire)**: All 31 code/spec repositories ship byte-identical `schemas/contracts/` verified via `tools/verify_contracts.py` on every push.
- **Contributions**: Require DCO 1.1 sign-off (`git commit -s`) under `Apache-2.0`. Contact: [`space@sysruna.com`](mailto:space@sysruna.com) · Website: [`www.sysruna.com`](https://www.sysruna.com)

## Dual-Mode UX & Cross-Room Security — RFC-001 (v2)

All Sysruna core services now ship **RFC-001 (v2)** (`v0.3.0` wire schemas locked across all 31 code/spec repositories; base contracts locked at `v0.2.2`):

- **4-Stage Modular Themes (`EreOn v1.3.0`)**: instant switching between `minimal-assistant` (single timeline), `classic-messenger` (split pane), and `retro-buddy` (1st-gen buddy popup) over one headless store.
- **Multi-Room & Read Receipts (`syncdok v0.3.0`)**: automatic `is_private_only` / `owner_present` protection flags, 3-mode group routing (`orchestrator` / `mention_only` / `router_classified`), `max_agent_hops=3`, and `context_loaded`-gated unread counters.
- **Zero-Leak Cross-Room Sharing (`memseal` + `vestmd` + `knokup` + `brefin v0.3.0`)**: mandatory JCS-bound owner approval for external or owner-absent rooms, artifact subset selection, single-use `409` replay protection, and zero-leak notifications.
- **One-Click Friend Onboarding (`sigpass v0.3.0` + `rolemd v1.3.0` + `ereon v1.3.0`)**: atomic `POST /v1/friends/onboard` verification, role compilation, minimal policy binding, and DM creation.
- Full specification: [`docs/RFC-001-DUAL-MODE-UX.md`](https://github.com/Sysruna/.github/blob/main/docs/RFC-001-DUAL-MODE-UX.md)
