"""Exact rational interval checks of the closed-form facts used in the paper, over the whole box
0.9495 <= a <= 0.9505, 1.99 <= c <= 2.01 (horizon radii a < 1 < c, fourth root -(1+a+c)).
Every number is a Fraction; an interval is a pair (lo, hi). No floating point enters a decision.
Run: python3 box_constants.py        prints one line per fact, then ALL PASS or FAIL.
"""
import sys
from fractions import Fraction as F
from math import isqrt

A0, A1, C0, C1 = F("0.9495"), F("0.9505"), F("1.99"), F("2.01")
N = 40         # the box is cut into N x N cells
ok = True

def I(x): return x if isinstance(x, tuple) else (F(x), F(x))
def add(x, y): x, y = I(x), I(y); return (x[0] + y[0], x[1] + y[1])
def sub(x, y): x, y = I(x), I(y); return (x[0] - y[1], x[1] - y[0])
def mul(x, y):
    x, y = I(x), I(y); p = [u * v for u in x for v in y]; return (min(p), max(p))
def div(x, y):
    y = I(y); assert y[0] > 0; return mul(x, (1 / y[1], 1 / y[0]))
def sq(x): x = I(x); assert x[0] >= 0; return (x[0] ** 2, x[1] ** 2)
def sqrt(x):   # outward rational enclosure of the square root, denominator 10^12
    q = 10 ** 12; lo = isqrt(int(x[0] * q * q)); hi = isqrt(int(x[1] * q * q)) + 1
    assert F(lo, q) ** 2 <= x[0] and F(hi, q) ** 2 >= x[1]; return (F(lo, q), F(hi, q))
def hull(L): return (min(x[0] for x in L), max(x[1] for x in L))

def cell(a, c):
    e1 = add(add(a, 1), c); S = e1; e2 = add(add(a, c), mul(a, c)); e3 = mul(a, c)
    L = div(1, sub(mul(S, S), e2))                                   # Lambda/3
    M2 = mul(L, sub(mul(e2, S), e3)); Q2 = mul(L, mul(e3, S))        # 2M and Q^2
    km = div(mul(mul(div(L, 2), mul(sub(1, a), sub(c, a))), add(a, S)), sq(a))
    kp = mul(mul(div(L, 2), mul(sub(c, 1), sub(1, a))), add(1, S))
    kc = div(mul(mul(div(L, 2), mul(sub(c, 1), sub(c, a))), add(c, S)), sq(c))
    return dict(L=L, M2=M2, Q2=Q2, km=km, kp=kp, kc=kc)

def report(name, good, text):
    global ok; ok &= bool(good); print(("PASS " if good else "FAIL ") + name + ": " + text)

R = []
for i in range(N):
    for j in range(N):
        a = (A0 + (A1 - A0) * F(i, N), A0 + (A1 - A0) * F(i + 1, N))
        c = (C0 + (C1 - C0) * F(j, N), C0 + (C1 - C0) * F(j + 1, N))
        g = cell(a, c); g["a"], g["c"] = a, c
        # photon sphere: larger root of r^2 - 3 M r + 2 Q^2 = 0
        M3 = mul(F(3, 2), g["M2"]); disc = sub(sq(M3), mul(8, g["Q2"])); assert disc[0] > 0
        rp = div(add(M3, sqrt(disc)), 2); g["rp"] = rp
        r2 = sq(rp); S = add(add(a, 1), c)                     # f/r^2 from the factored form of f
        g["U"] = div(mul(mul(mul(g["L"], sub(rp, 1)), sub(c, rp)), mul(sub(rp, a), add(rp, S))), sq(r2))
        q = sub(1, div(mul(2, g["Q2"]), r2)); g["q"] = q
        # (gamma_0)^2 = U q / 4 ; compare with (4 kappa_- / 5)^2
        g["g2"] = div(mul(g["U"], q), 4); g["ratio2"] = div(g["g2"], sq(g["km"]))
        # r f' = 2M/r - 2Q^2/r^2 - 2 L r^2 on [1, c], by cells of the radius
        m = []
        n = 24
        for k in range(n):
            r = (1 + (c[1] - 1) * F(k, n), 1 + (c[1] - 1) * F(k + 1, n)); rr = sq(r)
            m.append(sub(sub(div(g["M2"], r), div(mul(2, g["Q2"]), rr)), mul(mul(2, g["L"]), rr)))
        g["rfp"] = hull(m); R.append(g)

d = lambda x: "%.6f" % float(x)
H = lambda k: hull([g[k] for g in R])
km_kp = hull([div(g["km"], g["kp"]) for g in R]); km_kc = hull([div(g["km"], g["kc"]) for g in R])
report("damping below kappa_+", F(4, 5) * km_kp[1] < 1, "(4/5) kappa_-/kappa_+ <= " + d(F(4, 5) * km_kp[1]))
report("damping below kappa_c", F(4, 5) * km_kc[1] < 1, "(4/5) kappa_-/kappa_c <= " + d(F(4, 5) * km_kc[1]))
rp, cc = H("rp"), H("c")
report("photon sphere inside (1, r_c)", rp[0] > 1 and rp[1] < C0, "r_ph in [%s, %s]" % (d(rp[0]), d(rp[1])))
report("trapping rate", H("ratio2")[0] > F(16, 25) and H("ratio2")[0] > F(144, 25) and H("q")[0] > 0,
       "(gamma_0/kappa_-)^2 >= " + d(H("ratio2")[0]) + ", so gamma_0 > (12/5) kappa_-")
x = H("rfp"); report("l(l+1) + r f' > 0 for l >= 1", x[0] > -2, "r f' in [%s, %s]" % (d(x[0]), d(x[1])))
lo = min(100 * 42 ** 2 * g["kp"][0] ** 2 - 121 * 12 * g["U"][1] for g in R)
hi = max(100 * 42 ** 2 * g["kp"][1] ** 2 - 121 * 20 * g["U"][0] for g in R)
report("cut 42 kappa_+ against 1.1 s_c, l <= 3", lo > 0, "(42 kappa_+)^2 > 1.21 * 12 * U_ph")
report("cut 42 kappa_+ against 1.1 s_c, l >= 4", hi < 0, "(42 kappa_+)^2 < 1.21 * 20 * U_ph")
QM = hull([div(mul(4, g["Q2"]), sq(g["M2"])) for g in R]); LM = hull([mul(F(3, 4), mul(g["L"], sq(g["M2"]))) for g in R])
print("INFO Q^2/M^2 in [%s, %s], Lambda M^2 in [%s, %s], kappa_-/kappa_+ in [%s, %s]" % tuple(map(d, QM + LM + km_kp)))
print("INFO kappa_-/kappa_c <= %s, U_ph in [%s, %s], kappa_+ in [%s, %s]" % tuple(map(d, (km_kc[1],) + H("U") + H("kp"))))
print("ALL PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
