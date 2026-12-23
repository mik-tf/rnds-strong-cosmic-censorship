#!/usr/bin/env bash
# Build cert_rnds_scc_box.c at -O0 and -O2, audit, run every tile of a list, hash the outputs.
# Usage: bash replay_box.sh /absolute/job/dir tiles.txt "O2 O0" [processes]
set -euo pipefail
JOB=${1:?absolute job dir}; case "$JOB" in /*) ;; *) echo "need an absolute path" >&2; exit 2;; esac
TILES=$(realpath "${2:?tile list}"); LEVELS=${3:-"O2 O0"}; P=${4:-4}; BP=4; BQ=5
SRC=$(cd "$(dirname "$0")" && pwd)/cert_rnds_scc_box.c
load=$(cut -d. -f1 /proc/loadavg); avail=$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)
if [ "$load" -gt 40 ] || [ "$avail" -lt 12 ]; then echo "STOP: load $load, available ${avail} GB" >&2; exit 3; fi
mkdir -p "$JOB/build"; export TMPDIR="$JOB/build"
FLAGS="-std=c99 -Wall -ffp-contract=off -frounding-math -fno-fast-math -mno-fma -fno-builtin"
for o in $LEVELS; do
  mkdir -p "$JOB/$o"
  gcc $FLAGS "-$o" -o "$JOB/build/cert_$o" "$SRC" -lm 2> "$JOB/build/$o.warn"
  objdump -d --no-show-raw-insn "$JOB/build/cert_$o" > "$JOB/build/$o.asm"
  echo "$o fma=$(grep -Ec 'vfn?m(add|sub)' "$JOB/build/$o.asm" || true) hwsqrt=$(grep -Ec 'sqrt[sp][sd]' "$JOB/build/$o.asm" || true) x87=$(awk -F'\t' 'NF>1{print $2}' "$JOB/build/$o.asm" | awk '$1 ~ /^f/ {n++} END {print n+0}')" > "$JOB/audit.$o"
  if nm -u "$JOB/build/cert_$o" | grep -E ' (exp|log|sin|cos|tan|pow|sqrt|hypot)f?l?(@|$)'; then echo "libm function used" >&2; exit 4; fi
  echo "$o undefined: $(nm -u "$JOB/build/cert_$o" | awk '{print $NF}' | sort | tr '\n' ' ')" >> "$JOB/audit.$o"
  cat "$JOB/audit.$o"; grep -q "^$o fma=0 hwsqrt=0 x87=0\$" "$JOB/audit.$o"
  # finished outputs are kept, so a rerun with a refined list only computes the new tiles
  xargs -P "$P" -L 1 bash -c 'f="'"$JOB/$o"'/$1_$2_$3_$4_$5.txt"; [ -s "$f" ] || { "'"$JOB/build/cert_$o"'" "$1" "$2" "$3" "$4" '"$BP $BQ"' "$5" > "$f.part" || true; mv "$f.part" "$f"; }' _ < "$TILES"
  while read -r a b c d p; do cat "$JOB/$o/${a}_${b}_${c}_${d}_$p.txt"; done < "$TILES" > "$JOB/all.$o.txt"
  (cd "$JOB/$o" && while read -r a b c d p; do sha256sum "${a}_${b}_${c}_${d}_$p.txt"; done < "$TILES") > "$JOB/SHA256SUMS.$o"
  echo "$o tiles=$(wc -l < "$TILES") PASS=$(grep -c '^RESULT .* PASS$' "$JOB/all.$o.txt" || true) subboxes=$(grep -o 'boxes=[0-9]*' "$JOB/all.$o.txt" | cut -d= -f2 | awk '{n+=$1} END {print n}')"
done
if [ -f "$JOB/SHA256SUMS.O0" ] && [ -f "$JOB/SHA256SUMS.O2" ]; then cmp "$JOB/SHA256SUMS.O0" "$JOB/SHA256SUMS.O2" && echo "O0 == O2 byte-identical"; fi
