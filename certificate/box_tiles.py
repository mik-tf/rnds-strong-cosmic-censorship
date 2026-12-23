"""Tile list for the open box run, and an exact check that a list covers the box for every part.
make:   python3 box_tiles.py make a0 a1 c0 c1 > tiles
split:  python3 box_tiles.py split tiles fails > tiles2   (replaces each failed tile by 4 children)
check:  python3 box_tiles.py check tiles a0 a1 c0 c1      (rational arithmetic, no floats)
"""
import sys
from fractions import Fraction as F
from decimal import Decimal as D
SIZE = {1: ("0.0005", "0.005"), 2: ("0.0005", "0.005"), 3: ("0.0005", "0.005"), 4: ("0.0005", "0.005"),
        50: ("0.0002", "0.002"), 51: ("0.0002", "0.002"), 52: ("0.0002", "0.002"), 53: ("0.0001", "0.001")}
def s(d): return format(d.normalize(), "f")
def make(b):
    a0, a1, c0, c1 = map(D, b)
    for p in (53, 52, 4, 3, 51, 50, 2, 1):
        h, k = map(D, SIZE[p]); a = a0
        while a < a1:
            c = c0
            while c < c1:
                print(s(a), s(min(a + h, a1)), s(c), s(min(c + k, c1)), p); c += k
            a += h
def read(f): return [tuple(l.split()) for l in open(f) if l.strip()]
def split(f, g):
    bad = set(read(g))
    for t in read(f):
        if t not in bad: print(*t); continue
        a0, a1, c0, c1 = map(D, t[:4]); am, cm = (a0 + a1) / 2, (c0 + c1) / 2
        for x in ((a0, am), (am, a1)):
            for y in ((c0, cm), (cm, c1)): print(s(x[0]), s(x[1]), s(y[0]), s(y[1]), t[4])
def check(f, b):
    a0, a1, c0, c1 = map(F, b); T = read(f); ok = True
    for p in SIZE:
        R = [tuple(map(F, t[:4])) for t in T if t[4] == str(p)]
        A = sorted({a0, a1} | {r[i] for r in R for i in (0, 1)}); C = sorted({c0, c1} | {r[i] for r in R for i in (2, 3)})
        un = 0
        for x, y in zip(A, A[1:]):
            if x < a0 or y > a1: continue
            col = [r for r in R if r[0] <= x and y <= r[1]]
            un += sum(1 for u, v in zip(C, C[1:]) if u >= c0 and v <= c1 and not any(r[2] <= u and v <= r[3] for r in col))
        print("part", p, "tiles", len(R), "uncovered cells", un); ok &= un == 0 and len(R) > 0
    print("COVER", "PASS" if ok else "FAIL"); return 0 if ok else 1
if __name__ == "__main__":
    m = sys.argv[1]
    sys.exit(make(sys.argv[2:6]) if m == "make" else split(*sys.argv[2:4]) if m == "split" else check(sys.argv[2], sys.argv[3:7]))
