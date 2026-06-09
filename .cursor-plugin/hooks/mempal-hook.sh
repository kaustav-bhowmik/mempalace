#!/usr/bin/env bash
set -euo pipefail
HOOK_NAME="${1:?Usage: mempal-hook.sh <hook-name>}"
mempalace hook run --hook "$HOOK_NAME" --harness cursor
