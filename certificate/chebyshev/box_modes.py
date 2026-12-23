# Floating point cross-check of the open box (not part of the proof).
# Chebyshev collocation in r for the scalar modes, horizons (a,1,c). No code shared with the C99 certificate.
# A mode counts only if two resolutions (44 and 56) agree to 1e-6; growing modes would be listed too.
# Columns: lowest -Im(w)/kappa_- over nonzero modes for each l, then the photon sphere line (large l).
import sys,os
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import numpy as np, scipy.linalg as sl
import random
from multiprocessing import Pool
def geom(a,c):
    s=1+a+c; L=1/( (1+a+c)**2-(a+c+a*c) )  # r^4 coefficient: sum pairs of roots = -1/L
    f=lambda r:-L/r**2*(r-1)*(r-c)*(r-a)*(r+s)
    twoM=L*((a+c+a*c)*s-a*c); Q2=L*a*c*s
    km=.5*L/a**2*(1-a)*(c-a)*(a+s); kp=.5*L*(c-1)*(1-a)*(1+s); kc=.5*L/c**2*(c-1)*(c-a)*(c+s)
    return L,s,twoM,Q2,km,kp,kc
def ph(a,c):
    L,s,M2,Q2,km,kp,kc=geom(a,c)
    r=(1.5*M2+np.sqrt(2.25*M2**2-8*Q2))/2
    f=1-M2/r+Q2/r**2-L*r*r; U=f/r**2
    # U=1/r^2-M2/r^3+Q2/r^4-L
    U2=6/r**4-12*M2/r**5+20*Q2/r**6
    return .5*np.sqrt(-U2*f*f/(2*U)),np.sqrt(U),r
def qnm(l,N,a,c):
    L,s,M2,Q2,km,kp,kc=geom(a,c)
    j=np.arange(N+1);y=np.cos(np.pi*j/N);w=np.ones(N+1);w[0]=w[-1]=2;w*=(-1.)**j
    X=y[:,None]-y[None,:];D=np.outer(w,1/w)/(X+np.eye(N+1));D-=np.diag(D.sum(1))
    h=(c-1)/2;r=(1+c)/2+h*y;D=D/h
    P=(r-a)*(r+s)*L/r**2; f=(r-1)*(c-r)*P; fr=M2/r**2-2*Q2/r**3-2*L*r
    q=1/h**2/P
    A0=np.diag(f)@D@D+np.diag(fr)@D-np.diag(l*(l+1)/r**2+fr/r)
    A1=1j*(2*np.diag(y)@D+np.eye(N+1)/h);A2=np.diag(q);I=np.eye(N+1);Z=0*I
    return sl.eigvals(np.block([[Z,I],[-A0,-A1]]),np.block([[I,Z],[Z,A2]]))
def modes(l,a,c,N1=44,N2=56,tol=1e-6,top=3):
    km=geom(a,c)[4];x=qnm(l,N1,a,c);b=qnm(l,N2,a,c);x=x[np.isfinite(x)];b=b[np.isfinite(b)]
    return sorted([(-w.imag/km,abs(w.real)) for w in x if min(abs(b-w))<tol and w.real>-1e-7 and abs(w)>1e-6 and -w.imag<3*km])[:top]
LS=[0,1,2,3,4,5,6,8,10]
def job(p):
    a,c=p;g=geom(a,c);m=[modes(l,a,c) for l in LS]
    return a,c,[x[0][0] if x else float("nan") for x in m],ph(a,c)[0]/g[4]
if __name__=="__main__":
    A=[.9495,.95,.9505];C=[1.99,2.,2.01]
    random.seed(21);pts=[(a,c) for a in A for c in C]+[(random.uniform(.9495,.9505),random.uniform(1.99,2.01)) for _ in range(12)]
    print("     r-        rc    | "+" ".join(f"l={l:<4d}" for l in LS)+"| photon | min")
    worst=9
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 4) as P:
        for a,c,lo,g in P.imap(job,pts):
            if any(v!=v for v in lo): print("NO CONVERGED MODE",a,c,lo);worst=-9;continue
            m=min(lo+[g]);worst=min(worst,m)
            print(f"{a:.7f} {c:.7f} | "+" ".join(f"{v:.4f}" for v in lo)+f" | {g:.4f} | {m:.4f}",flush=True)
    print(f"points={len(pts)} lowest={worst:.4f} (certified strip depth 0.8) {'AGREES' if worst>.8 else 'DISAGREES'}")
