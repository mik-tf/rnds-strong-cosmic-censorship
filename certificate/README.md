# Certificate for the mode free strip

This folder holds the computer-assisted part of the proof of the main theorem. The parameters are the inner horizon in `[0.9495, 0.9505]` and the cosmological horizon in `[1.99, 2.01]`, with the event horizon at 1. The strip has depth `4/5` of the surface gravity of the Cauchy horizon.

| File | Content |
|---|---|
| `cert_rnds_scc_box.c` | C99 interval program, directed rounding, no external library |
| `box_tiles.py`, `box_tiles.txt` | generator and list of the 382 tiles |
| `replay_box.sh` | builds the program, runs a list of tiles, hashes the outputs, audits the disassembly |
| `fast_check.sh`, `full_check.sh` | the two checks behind `make fast` and `make full` |
| `exact/box_constants.py` | exact rational interval check of the constants in Table 1 of the paper |
| `exact/box_constants.out` | recorded output of that check |
| `chebyshev/box_modes.py`, `chebyshev/box_modes.out` | floating-point cross-check at 21 points and its recorded output |
| `expected/` | recorded result lines, output hashes and disassembly audits for `-O0` and `-O2`, and the log of a full run (`full_check.log`) |
| `SHA256SUMS` | hashes of the files in this folder |

## Commands

- `make fast` runs the exact check of the constants and one tile of each of the eight parts at `-O0` and `-O2`, and compares them with the record. Measured time: 52 seconds with `P=8`. It tests the set-up on 8 of the 382 tiles. It does not verify the theorem.
- `make full` verifies the whole box: the tiles cover the parameters and the frequency regions, all 382 tiles pass at both levels, the outputs are byte-identical and equal to the record, and the audit finds no fused multiply-add, no hardware square root and no x87 instruction. Measured time: 20 minutes with `P=28` on an Intel Xeon E5-2640 v2.
- `make chebyshev` recomputes the modes at 21 points in ordinary floating point. It needs `numpy` and `scipy`. It is a consistency check and is not part of the proof.
- `make sums` checks the hashes of the files in this folder.

Set the number of processes with `P=` and the output folder with `JOB=`. The default output folder is `run/`.

## What a pass means

The full check covers 560,651 interval boxes, with 0 failed and 0 left unproved. The recorded run used gcc 15.2.0 on x86-64. The analytic reduction to these inequalities is in the paper. The conclusion also relies on the compiler and the processor following the rules of IEEE 754 arithmetic, and on the C library reading and printing decimals in the current rounding direction, as the GNU C library does.
