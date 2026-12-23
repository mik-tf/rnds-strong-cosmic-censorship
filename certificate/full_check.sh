#!/usr/bin/env bash
# Full verifier: every tile of the box at -O0 and -O2, compared with the recorded hashes.
# Usage: bash full_check.sh /absolute/job/dir [processes]
set -euo pipefail
JOB=${1:?absolute job dir}; P=${2:-4}; HERE=$(cd "$(dirname "$0")" && pwd)
python3 "$HERE/box_tiles.py" check "$HERE/box_tiles.txt" 0.9495 0.9505 1.99 2.01
python3 "$HERE/exact/box_constants.py"
bash "$HERE/replay_box.sh" "$JOB" "$HERE/box_tiles.txt" "O2 O0" "$P"
n=$(wc -l < "$HERE/box_tiles.txt")
for o in O2 O0; do
  [ "$(grep -c '^RESULT .* PASS$' "$JOB/all.$o.txt")" = "$n" ] || { echo "a tile did not pass at $o" >&2; exit 1; }
  cmp "$JOB/SHA256SUMS.$o" "$HERE/expected/SHA256SUMS.$o"
done
echo "FULL CHECK PASS: $n of $n tiles pass at both levels and match the record"
