#!/usr/bin/env bash
# Safe Ansible playbook runner with mandatory logging and optional --apply mode.
set -Eeuo pipefail

PLAYBOOK="${1:-}"
MODE="${2:---check}"
LOG_DIR="${LOG_DIR:-./logs}"

if [[ -z "$PLAYBOOK" ]]; then
  echo "Usage: $0 <playbook.yml> [--check | --apply]" >&2
  exit 2
fi

mkdir -p "$LOG_DIR"
STAMP="$(date +%Y%m%d-%H%M%S)"
LOG_FILE="${LOG_DIR}/ansible_${STAMP}.log"

ARGS=(-i inventory/cmdb.example.csv)
if [[ "$MODE" != "--apply" ]]; then
  ARGS+=(--check --diff)
  echo "==> Running in DRY-RUN (--check --diff) mode. Pass --apply to make changes."
fi

echo "==> Executing ansible-playbook ${PLAYBOOK} (log: ${LOG_FILE})"
ansible-playbook "${ARGS[@]}" "$PLAYBOOK" | tee "$LOG_FILE"
