# A quasinormal-mode free strip and linear scalar strong cosmic censorship on an open family of Reissner-Nordström-de Sitter black holes

Michaël Perreault (ORCID 0009-0003-0017-7658), Independent researcher.

Version 1.0.2, 2026-12-24.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25582453.svg)](https://doi.org/10.5281/zenodo.25582453)
(DOI: [10.5281/zenodo.25582453](https://doi.org/10.5281/zenodo.25582453))

## Main results

For the linear massless scalar wave equation on the Reissner-Nordström-de Sitter black holes with horizons at r = a, 1 and c, for every (a, c) in [0.9495, 0.9505] x [1.99, 2.01]:

- the only quasinormal mode with Im ω ≥ -(4/5) κ_-, for any angular momentum, is the simple constant mode ω = 0, where κ_- is the surface gravity of the Cauchy horizon;
- consequently, by the theorem of Hintz and Vasy, every solution with smooth initial data extends across the Cauchy horizon with locally square integrable first derivatives.

The linear scalar analogue of the Christodoulou formulation of strong cosmic censorship, for smooth data, therefore fails on this whole family. Nothing is proved about the nonlinear Einstein equations or about rough data. The exact hypotheses are in the statements in the paper.

A gap of (3/5) κ_- at the single black hole (19/20, 1, 2), which lies inside this family, was obtained earlier by Neko2333OWO (https://doi.org/10.5281/zenodo.24285821).

## Contents

- `paper.md`, `rnds-strong-cosmic-censorship.pdf`: the paper.
- `intro/`: a shorter introduction.
- `figures/`: the figures and the program that draws them.
- `certificate/`: the C99 certifier, its tiles, the recorded results, the exact constants and a floating-point cross-check. Its own README describes each file.
- `PROVENANCE.md`: how the work was done.

## Verification

On Linux with gcc and Python 3:

```
cd certificate
make fast P=8
make full P=8
```

`make fast` runs 8 of the 382 tiles, takes about a minute, and checks the set-up, not the theorem. `make full` runs all 382 tiles at two optimisation levels and compares them with the record. It took about 20 minutes with 28 processes on a 2.0 GHz server. The floating-point cross-check needs NumPy and SciPy and is not part of the proof.

## Licenses

The paper, introduction and figures are under CC BY 4.0 (`LICENSE-paper.md`). The code is under the MIT license (`LICENSE`).
