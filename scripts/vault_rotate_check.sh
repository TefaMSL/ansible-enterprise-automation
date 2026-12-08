#!/usr/bin/env bash
# Audit group_vars/host_vars vault files to guarantee no unencrypted vault.yml is committed.
set -Eeuo pipefail

ROOT_DIR="${1:-.}"
FAILED=0

while IFS= read -r -d '' file; do
  first_line="$(head -n 1 "$file" || true)"
  if [[ "$first_line" != \$ANSIBLE_VAULT\;* ]]; then
    echo "ERROR: Unencrypted vault file detected: ${file}" >&2
    FAILED=1
  else
    echo "OK (encrypted): ${file}"
  fi
done < <(find "$ROOT_DIR" -type f -name '*vault*.yml' -print0 2>/dev/null)

exit "$FAILED"
