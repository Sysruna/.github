# Four-Zone License Policy

Technical boundary rules for integrating third-party dependencies, assets, and datasets into Apache-2.0 `Sysruna` repositories.

- **Zone 1 (Permissive Core)**: `Apache-2.0`, `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `CC0-1.0`, `CDLA-Permissive-2.0`. Direct inclusion and linking permitted with copyright/NOTICE preservation.
- **Zone 2 (Separated Files / Asset Packs / Collective Data)**: File-level weak copyleft (`MPL-2.0`), media assets (`CC-BY-4.0`), public data (`KOGL-Type-1`), and `ODbL-1.0` produced works. Keep physically separated from core source trees and collective non-ODbL databases; include attribution and modification notices.
- **Zone 3 (Process / IPC Boundary Only)**: `LGPL-3.0`, `GPL`, `AGPL-3.0`. Never link or vendor into core Apache-2.0 repositories. Isolate behind standalone container HTTP/GraphQL/SIP IPC boundaries or replace with Zone 1 alternatives.
- **Zone 4 (External BYOK Only)**: `ELv2`, `SSPL`, `BSL`, `PolyForm`, non-commercial (`NC`) model weights. Prohibited from repository dependencies; invoke strictly through user-supplied external BYOK adapters.
