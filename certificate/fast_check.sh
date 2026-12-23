#!/usr/bin/env bash
# Fast check: exact cover of the box, exact closed-form facts, then one tile of every part at -O0 and -O2,
# compared with the recorded hashes. It tests the build and the record. It does not prove the theorem.
# Usage: bash fast_check.sh /absolute/job/dir [processes]
set -euo pipefail
JOB=${1:?absolute job dir}; P=${2:-4}; HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$JOB"
python3 "$HERE/box_tiles.py" check "$HERE/box_tiles.txt" 0.9495 0.9505 1.99 2.01
python3 "$HERE/exact/box_constants.py"
awk '!seen[$5]++' "$HERE/box_tiles.txt" > "$JOB/fast_tiles.txt"
# the two optimisation levels do not depend on each other, so they run side by side
bash "$HERE/replay_box.sh" "$JOB/a" "$JOB/fast_tiles.txt" O2 "$P" & p2=$!
bash "$HERE/replay_box.sh" "$JOB/b" "$JOB/fast_tiles.txt" O0 "$P" & p0=$!
wait "$p2"; wait "$p0"
cmp "$JOB/a/SHA256SUMS.O2" "$JOB/b/SHA256SUMS.O0"; echo "O0 == O2 byte-identical"
while read -r h f; do grep -qx "$h  $f" "$HERE/expected/SHA256SUMS.O2" || { echo "DIFFERS from the record: $f" >&2; exit 1; }; done < "$JOB/a/SHA256SUMS.O2"
echo "FAST CHECK PASS: $(wc -l < "$JOB/fast_tiles.txt") of $(wc -l < "$HERE/box_tiles.txt") tiles match the record"
