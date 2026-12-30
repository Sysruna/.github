# AGENTS.md — Sysruna `.github`

## Purpose
Organization-wide governance, profile landing page, reusable GitHub Actions workflows, four-zone license policy, and AI discovery indexes (`llms.txt`) for all 31 code/spec modules under `https://github.com/Sysruna`.

## Key Files
- `profile/README.md` — GitHub org profile page (`https://github.com/Sysruna`)
- `profile/llms.txt` & `llms.txt` — Machine-readable index of all 31 code/spec repositories
- `.github/workflows/reusable-oss-checks.yml` — Shared CI verification workflow
- `.github/workflows/dco.yml` — DCO 1.1 sign-off check
- `scripts/verify_license_zones.py` — Four-zone Apache-2.0 / Category-X license audit
- `docs/RFC-001-DUAL-MODE-UX.md` — Dual-mode UX & cross-room share protocol specification

## Boundaries & Invariants
1. Keep module counts synchronized across `profile/README.md`, `README.md`, `llms.txt`, and `profile/llms.txt` (currently `26` code/spec modules + `.github` = `27` total repos).
2. Always sign commits with DCO 1.1 (`git commit -s`).
3. Never commit private infrastructure addresses, host paths, tokens, or marketing slogans.
4. Run `python3 scripts/verify_license_zones.py` before pushing changes.
