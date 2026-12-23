# make fast : exact checks and one tile of each part (about a minute with P=8)
# make full : every tile at -O0 and -O2 (20 minutes with P=28 on a 2.0 GHz Xeon)
# make chebyshev : floating-point cross-check at 21 points
# make sums : check the hashes of the files in this folder
JOB ?= $(CURDIR)/run
P ?= 4
.PHONY: fast full chebyshev sums
fast:
	bash fast_check.sh $(JOB)/fast $(P)
full:
	bash full_check.sh $(JOB)/full $(P)
chebyshev:
	python3 chebyshev/box_modes.py
sums:
	sha256sum -c SHA256SUMS
