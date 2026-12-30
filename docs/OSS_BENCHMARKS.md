# Trending Open-Source Benchmarking Log (`v0.2.2` / `2026-12-22`)

Every adopted improvement strictly respects Sysruna principles: **permissive licenses only (`Apache-2.0` / `MIT` / `BSD`)**, **ToS-Safe**, **Zero-Secret**, and **lightweight standalone MSA** with zero heavy runtime bloat.

| Source OSS Repository | License | Target Sysruna Repo(s) | Applied Pattern & Rationale | Verification |
| :--- | :---: | :--- | :--- | :--- |
| [`stacklok/toolhive`](https://github.com/stacklok/toolhive) | `Apache-2.0` | `Sysruna/toolskim` | Per-caller namespace/tool allow-lists & SHA-256 JCS `inputSchema` pin verification (`POST /v1/tools/verify-pin`, `409 schema_pin_drift`) against MCP rug-pulls | `ToolskimHardeningTest` |
| [`MaximHQ/bifrost`](https://github.com/MaximHQ/bifrost) | `Apache-2.0` | `Sysruna/wayve`, `Sysruna/toolskim` | Virtual-key deny-by-default model/tool allow-list filtering (`allowed_models`, `allowedNamespaces`, `denyTools`) | `WayveTestSuite` / `ToolskimHardeningTest` |
| [`getzep/graphiti`](https://github.com/getzep/graphiti) | `Apache-2.0` | `Sysruna/memseal` | Bi-temporal fact superseding (`factKey` + `supersedesId`, closing prior `valid_until` intervals while preserving `includeHistorical` recall) | `MemsealBiTemporalTest` |
| [`letta-ai/letta`](https://github.com/letta-ai/letta) | `Apache-2.0` | `Sysruna/memseal` | Strict `<500`-token Core Memory block separated from archival recall | `MemsealTestSuite` |
| [`agentgateway/agentgateway`](https://github.com/agentgateway/agentgateway) | `Apache-2.0` | `Sysruna/sigpass` | A2A `v1.0.1` Agent Card JWS verification (`POST /v1/a2a/verify-card`, `422 invalid_agent_card_signature`) & OAuth 2.1 RFC 8707 audience binding | `SigpassCardVerifierTest` |
| [`livekit/agents`](https://github.com/livekit/agents) · [`pipecat-ai/pipecat`](https://github.com/pipecat-ai/pipecat) | `Apache-2.0` / `BSD-2-Clause` | `Sysruna/clearsip` | Transport-neutral pipeline profiles (`livekit-v1.8` \| `pipecat-ws`), opening AI disclosure barge-in lock (`POST /v1/calls/<id>/disclosure-ack`), and DTMF keypad PII scrubber | `ClearsipTestSuite` |
| [`PrefectHQ/fastmcp`](https://github.com/PrefectHQ/fastmcp) | `Apache-2.0` | `toolskim`, `memseal`, `sigpass`, `clearsip`, `wayve`, `kaged`, `knokup`, `relaypad`, `safedok`, `vestmd` | MCP tool `annotations` (`readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`) & standard `GET /ready` (`/readyz`) readiness probes | Unit tests across all runtime repos |
| [`hatchet-dev/hatchet`](https://github.com/hatchet-dev/hatchet) | `MIT` | `Sysruna/ereon`, `Sysruna/fromfive` | Per-service 3-state circuit breakers, concurrency bulkheads, bounded timeouts/retries, graceful degradation, and `IdempotencyCache` replay deduplication | `EreOnFaultIsolationTest` & live chaos pause test |

## Wave 2 Benchmarks — Notifications, Runtime Security & Promoted Modules (`2026-12-29`)

| Source OSS / Standard | License / Spec | Target Sysruna Repo(s) | Applied Pattern & Rationale |
| :--- | :---: | :--- | :--- |
| [`containrrr/shoutrrr`](https://github.com/containrrr/shoutrrr) · [`gotify/server`](https://github.com/gotify/server) | `MIT` | `Sysruna/brefin` | Multi-channel one-way fan-out (SMTP/Telegram/Web Push/Webhook), SHA-256 burst dedup, quiet hours |
| [`OWASP/AI-Exchange`](https://owaspai.org/) · [`ocsf/ocsf-schema`](https://github.com/ocsf/ocsf-schema) · `OTel GenAI` | `CC-BY-SA-4.0` / `Apache-2.0` | `Sysruna/gorigate`, `Sysruna/spanproof` | Dual-plane Fail-Closed ACS guardian (`<=2ms` Fast-Path), `checkpoint_only` forensic hold, OCSF/OTel dual-emit |
| [`google-research/camel`](https://arxiv.org/abs/2503.18813) | Open Research | `Sysruna/gorigate` | Strict control/data separation in async semantic judge |
| `KOGL` / `CDLA-2.0` / `ODbL` Four-Zone | Open Data Specs | `Sysruna/cellvane` | Spatiotemporal weather/grid indexing isolated from base-map ODbL adapters |
| `RFC 9309` (`robots.txt`) | IETF Standard | `Sysruna/siftdex` | Compliant crawl extraction & clean Markdown distillation for LLM context windows |
| `OpenTelemetry GenAI` · `pass@k` | `Apache-2.0` | `Sysruna/spanproof` | Trajectory audit, citation proof & deterministic regression release gates |
| `VRM` / Viseme Timeline Decoupling | `MIT` | `Sysruna/mimeroom` | Renderer-agnostic avatar packs, viseme cues & presence sync |
| Non-Custodial Intent Spec | Open Pattern | `Sysruna/podtap` | Zero-custody checkout intent drafting & strict miniapp manifest validation |
| `RFB 3.3/3.8` · HTTP/WS Bridge Boundary | Protocol Isolation | `Sysruna/keyhelm` | Zero-dep Node.js KVM/VNC broker keeping GPL/AGPL hardware stacks strictly outside core |

## Wave 3 Benchmarks — Grants, Zero-DB Intake, Privacy CRM, Evidence DAG & Spatial Display (`2026-12-30`)
| Reference / Standard | License | Sysruna Module | Key Design Adoption |
|---|---|---|---|
| Active-Only Grant Curation + `schema.org` | `Apache-2.0` / `CC BY 4.0` | `Sysruna/seednow` | Fail-Closed Retention, bilingual EN/KO UI & static RSS/ICS/MCP feeds |
| Standard Webhooks 1.0 + Turnstile + PKCS#8 | `Apache-2.0` | `Sysruna/askbay` | Zero-DB Workers intake, IPv6 `/64` buckets, 6-rule AI-agent sanitizer & DoH SSRF firewall |
| Korean Civil Act Arts. 767–777 + KASI + vCard 4.0 | `Apache-2.0` | `Sysruna/folkdex` | 5-state kinship FSM, 321B KASI lunar table (1900–2050), crypto-shredding HMAC audit chain |
| `origin-count` Citation DAG + C2PA | `Apache-2.0` | `Sysruna/factscan` (`siftdex`) | `headline_only` WAL, `<=120`-char span, zero `isFake` score & Fail-Closed outage states |
| Kooima (2008) + Three.js r187 + PIPC 2026-12 | `Apache-2.0` / `MIT` | `Sysruna/tiltmo` | Off-axis fixed window, RAM-only eye pose, KR light-pollution `zone_1..4` & active indicator gate |
