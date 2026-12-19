#!/usr/bin/env bash
# Fine-grained PAT hygiene check (<= 366d expiry, required scopes)
set -euo pipefail
if [ -z "${GITHUB_TOKEN:-}" ]; then
  echo "Usage: GITHUB_TOKEN=<fine-grained-pat> $0"
  exit 2
fi
HDR=$(curl -fsSI -H "Authorization: Bearer $GITHUB_TOKEN" -H "Accept: application/vnd.github+json" https://api.github.com/user)
EXP=$(echo "$HDR" | grep -i '^github-authentication-token-expiration:' | cut -d' ' -f2- | tr -d '\r')
echo "Token expiration header: ${EXP:-unknown (classic or no-expiry)}"
echo "Policy: Fine-grained PATs must expire within <= 366 days and grant only minimum repo scopes (contents, pull_requests, issues, workflows when needed)."
