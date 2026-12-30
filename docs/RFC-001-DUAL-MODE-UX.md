# RFC-001 (v2): Dual-Mode UX, Cross-Room Share Approval Protocol & 4-Stage Modular Themes

- **Status:** Implemented (2026-12-24)
- **Wire Schema Version:** `v0.3.0` (base `contracts` locked at `v0.2.2`)
- **Affected Repositories:** `ereon` (`v1.3.0`), `syncdok` (`v0.3.0`), `memseal` (`v0.3.0`), `vestmd` (`v0.3.0`), `knokup` (`v0.3.0`), `brefin` (`v0.3.0`), `sigpass` (`v0.3.0`), `rolemd` (`v1.2.0`)
- **Standards:** JSON Schema Draft 2020-12, RFC 9457 (Problem Details), RFC 8785 (JCS), OpenID AuthZEN 1.0, Poppy 1.0 / A2A

## 1. Architecture Overview

One shared backend engine powers both a **Single Assistant timeline** (`minimal-assistant`) and **1st-Gen Messenger layouts** (`classic-messenger`, `retro-buddy`) through a headless UI store and 4-stage declarative theme packs (`layout_preset`, `slots`, `tokens`, `assets`).

| Repository | Responsibility |
| :--- | :--- |
| `Sysruna/syncdok` (`v0.3.0`) | Multi-room model (`sql/schema_v3.sql`), automatic `is_private_only` / `owner_present` derivation, 3-mode group router (`orchestrator`, `mention_only`, `router_classified`), `max_agent_hops` loop guard, `context_loaded` read receipts, SSE stream |
| `Sysruna/memseal` (`v0.3.0`) | 3-layer memory (`L1_room_context` / `L2_cross_room` / `L3_owner_profile`), artifact PII-scan enforcement (HTTP 422), cross-room recall guard (HTTP 202 zero-leak waiting state) |
| `Sysruna/vestmd` (`v0.3.0`) | Cross-room share policy matrix (Invariants I1/I2), RFC 8785 JCS payload+artifact digest binding (I3), atomic single-use `v0.2.2` receipts, `vest-messenger-friend-minimal` preset |
| `Sysruna/knokup` (`v0.3.0`) | Owner 1-Tap share approval (`approved` / `modified` / `denied`), artifact subset selection, single-use consume (HTTP 409 on replay), zero-leak `brefin` escalation |
| `Sysruna/brefin` (`v0.3.0`) | `/.well-known/sysruna-service.json`, JSON-RPC 2.0 `/mcp`, `share_approval` / `room_mention` kinds, zero-leak `POST /v1/notifications/share-request` |
| `Sysruna/sigpass` (`v0.3.0`) | `POST /v1/friends/verify-card` (signed A2A JWS card, Sysruna URN, SSRF-guarded HTTPS URL, `sysruna://friend?...` QR) |
| `Sysruna/rolemd` (`v1.2.0`) | Enriched `POST /v1/compile` with `role_digest`, `intent_tags`, and `forbidden_actions` |
| `Sysruna/ereon` (`v1.3.0`) | `GET /v1/themes`, `POST /v1/friends/onboard`, `POST /v1/rooms/share`, headless store + 3 built-in theme packs |

## 2. Security Invariants (I1-I5)

- **I1 (Fail-Closed Cross-Room Isolation):** `source_room_id != target_room_id` memories and artifacts are denied by default. Errors, timeouts, and non-responses resolve to `denied`.
- **I2 (Mandatory Approval for Owner-Absent or External Rooms):** If `owner_present == false` or `is_private_only == false`, `knokup` approval cannot be bypassed.
- **I3 (TOCTOU Prevention via RFC 8785 JCS):** `vestmd` verifies the SHA-256 JCS digest over approved text and sorted approved artifact digests; tampered payloads or extra artifacts return HTTP `403`, replays return HTTP `409`.
- **I4 (Zero-Leak Waiting State):** Pending cross-room requests never disclose `source_room_id`, `mem_ids`, or memory summaries to target rooms, public status views, or `brefin` notifications.
- **I5 (Loop & Cost Guard):** Group agent-to-agent mentions increment `hop_count` and stop cleanly at `max_agent_hops` (default `3`).

## 3. Shared Wire Schemas (`v0.3.0`)

Locked under `schemas/contracts/contracts.lock.json` (`wire_schemas`) across core RFC-001 wire-enabled repositories (with base `v0.2.2` contracts locked across all 31 code/spec repositories):
- `schemas/room.schema.json` (`https://schemas.sysruna.com/syncdok/0.3.0/room.schema.json`)
- `schemas/read-receipt.schema.json` (`https://schemas.sysruna.com/syncdok/0.3.0/read-receipt.schema.json`)
- `schemas/memory-entry.schema.json` (`https://schemas.sysruna.com/memseal/0.3.0/memory-entry.schema.json`)
- `schemas/share-approval.schema.json` (`https://schemas.sysruna.com/knokup/0.3.0/share-approval.schema.json`)
- `schemas/theme-manifest.schema.json` (`https://schemas.sysruna.com/ereon/0.3.0/theme-manifest.schema.json`)
