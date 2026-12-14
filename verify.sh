#!/usr/bin/env bash
# Verify the Damnit AI benchmark receipts with two tools only: coreutils and python3.
#
#   ./verify.sh          # hash every receipt, check envelopes, check ratios
#   ./verify.sh --probe  # the same, plus a local timing probe on this machine
#
# It prints the sha256 of each receipt next to the value in SHA256SUMS.txt.
# If every line ends with OK, the files are unchanged.
set -u
cd "$(dirname "$0")"

echo "== 1. sha256 of every receipt against SHA256SUMS.txt =="
if command -v sha256sum >/dev/null 2>&1; then
  sha256sum -c SHA256SUMS.txt || { echo "MISMATCH: a receipt changed"; exit 1; }
else
  while read -r sum file; do
    [ -z "${sum:-}" ] && continue
    case "$sum" in \#*) continue ;; esac
    got=$(shasum -a 256 "$file" | awk '{print $1}')
    if [ "$got" = "$sum" ]; then echo "$file: OK"; else echo "$file: FAILED"; exit 1; fi
  done < SHA256SUMS.txt
fi

echo
echo "== 2. hardware envelope, ratios and score consistency =="
if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is needed for step 2. Install it, or run step 1 only."
  exit 1
fi
python3 verify_receipts.py "$@"
