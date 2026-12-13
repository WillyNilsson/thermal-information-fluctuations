#!/usr/bin/env bash
# Requires Python 3 and Elan/Lean; the checked-in toolchain and Lake manifest
# select the exact Lean and Mathlib versions. No local cache is distributed.
set -euo pipefail
formal_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
verification_dir="${1:-$formal_dir/../verification}"
python3 "$formal_dir/evidence.py" run "$verification_dir"
