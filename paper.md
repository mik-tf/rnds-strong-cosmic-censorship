---
title: "A quasinormal-mode free strip and linear scalar strong cosmic censorship on an open family of Reissner-Nordström-de Sitter black holes"
author: "Michaël Perreault"
description: "A computer-assisted proof that no quasinormal mode other than the constant lies above four fifths of the surface gravity of the Cauchy horizon, uniformly on an open two-parameter family of Reissner-Nordström-de Sitter black holes."
date: "2026-12-24"
format: "article"
toc: false
mainfont: "Latin Modern Roman"
monofont: "Latin Modern Mono"
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "A mode free strip on an open family of black holes"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    \numberwithin{theorem}{section}\numberwithin{lemma}{section}
    \makeatletter\AtBeginDocument{\let\c@corollary\c@theorem\let\thecorollary\thetheorem}\makeatother
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We study the scalar wave equation on Reissner-Nordström-de Sitter black holes with inner, event and cosmological horizons at $(r_-,1,r_c)$. For every $(r_-,r_c)$ in the box $[0.9495,0.9505]\times[1.99,2.01]$ and every angular momentum $l\ge0$ we prove that the only quasinormal mode with $\mathrm{Im}\,\omega\ge-\tfrac45\kappa_-$ is the simple constant mode $\omega=0$, $l=0$. Here $\kappa_-$ is the surface gravity of the Cauchy horizon. The first certified gap of this kind is due to Neko2333OWO [N], who proved a gap of $\tfrac35\kappa_-$ at the single black hole $(\tfrac{19}{20},1,2)$. That point lies strictly inside our box. We extend the result in two ways at once: from one point to an open two-parameter family, so that no fine-tuning of the parameters is involved, and from $\tfrac35\kappa_-$ to $\tfrac45\kappa_-$, a gap one third deeper. With the regularity theorem of Hintz and Vasy, linear waves with smooth data then have Sobolev regularity $H^{13/10}$ up to and across the Cauchy horizon, uniformly over the family. This is well beyond the $H^1$ threshold of the Christodoulou formulation of strong cosmic censorship, whose linear scalar analogue for smooth data therefore fails on every black hole of the family. The proof is computer-assisted. An exact reduction treats all large frequencies and angular momenta together, and an interval computation in C99 with directed rounding verifies the remaining inequalities on 382 parameter tiles.

**Keywords.** quasinormal modes; strong cosmic censorship; Reissner-Nordström-de Sitter; Cauchy horizon; spectral gap; computer-assisted proof; interval arithmetic.

*Version 1.0.2, 2026-12-24. DOI: [10.5281/zenodo.25582453](https://doi.org/10.5281/zenodo.25582453). CC BY 4.0.*

# Introduction {#sec.intro}

Strong cosmic censorship asks whether generic solutions of the Einstein equations can be extended past a Cauchy horizon. For black holes with a positive cosmological constant, linear waves decay exponentially outside the black hole, and their regularity at the Cauchy horizon depends on how fast they decay compared with the surface gravity $\kappa_-$ of that horizon. The decay rate is governed by the quasinormal modes.

Hintz and Vasy [HV] made this precise: a spectral gap larger than $\tfrac12\kappa_-$ puts linear waves in $H^1_{\mathrm{loc}}$ at the Cauchy horizon. Cardoso, Costa, Destounis, Hintz and Jansen [CCDHJ] computed the gap numerically and found values above $\tfrac12\kappa_-$ for black holes close to extremal charge. The first proof of such a gap at an explicit black hole is the certified computation of Neko2333OWO [N], published in November 2026. It establishes a gap of $\tfrac35\kappa_-$ at the parameters $(r_-,r_+,r_c)=(\tfrac{19}{20},1,2)$, and with it the failure of the linear scalar analogue of the Christodoulou formulation at that black hole.

![The parameter box. (a) The box and its tilings: four parts of the computation use 8 tiles each, three use 50 and one uses 200, which makes 382. The diamond marks the black hole of [N]. (b) The certified depth in units of the surface gravity of the event horizon.](figures/box.png){width=95%}

<!-- audio-description
Two panels over the same rectangle, with the inner horizon radius from 0.9495 to 0.9505 on the horizontal axis and the cosmological horizon radius from 1.99 to 2.01 on the vertical axis. The left panel shows three nested tilings, coarse to fine, and a diamond at the centre, the point treated by Neko2333OWO. The right panel shows contour lines of four fifths of the Cauchy horizon surface gravity divided by that of the event horizon, all between about 0.918 and 0.925.
-->

The present paper builds on that milestone and strengthens it in two directions at once. The point $(\tfrac{19}{20},1,2)$ lies strictly inside the box of parameters treated here, and the result holds on the whole box: an open family of black holes, stable under perturbation of the parameters. The certified gap is $\tfrac45\kappa_-$, which is one third deeper than $\tfrac35\kappa_-$ and well beyond the threshold $\tfrac12\kappa_-$, uniformly over the box. Figure 1 shows the box and the tiles on which the computation runs.

## Setting {#sec.setting}

The metric is $g=-f\,dt^2+f^{-1}dr^2+r^2g_{S^2}$ with
$$f(r)=1-\frac{2M}{r}+\frac{Q^2}{r^2}-\frac{\Lambda}{3}r^2 .$$
We use units in which the event horizon is at $r_+=1$. The inner (Cauchy) horizon is at $r_-<1$ and the cosmological horizon at $r_c>1$. The fourth root of $f$ is $r_0=-S$ with $S=1+r_-+r_c$. With $L=\Lambda/3$ the other constants are explicit:
$$L=\frac{1}{S^2-(r_-+r_c+r_-r_c)},\qquad 2M=L\big((r_-+r_c+r_-r_c)S-r_-r_c\big),\qquad Q^2=L\,r_-r_cS,$$
and
$$f(r)=-\frac{L}{r^2}(r-1)(r-r_c)(r-r_-)(r+S).$$
The surface gravities are $\kappa_h=\tfrac12|f_r(r_h)|$, that is
$$\kappa_-=\frac{L(1-r_-)(r_c-r_-)(r_-+S)}{2r_-^2},\quad \kappa_+=\frac{L(r_c-1)(1-r_-)(1+S)}{2},\quad \kappa_c=\frac{L(r_c-1)(r_c-r_-)(r_c+S)}{2r_c^2}.$$

Write $dx=dr/f$, let a prime denote $d/dx$ and put $\lambda^2=l(l+1)$. Fields of the form $e^{-i\omega t}r^{-1}u(r)Y_l$, with $Y_l$ a spherical harmonic of degree $l$, solve the wave equation when
$$u''+(\omega^2-V)u=0,\qquad V=f\left(\frac{\lambda^2}{r^2}+\frac{f_r}{r}\right).\tag{1.1}$$
A *quasinormal mode* is a nonzero solution $u$ equal to $e^{-i\omega x}$ times a smooth function at $r_+$ and to $e^{+i\omega x}$ times a smooth function at $r_c$. We write $\omega=\sigma-ia$, so $a$ is the decay rate of the mode. By the symmetry $\omega\to-\bar\omega$ we may take $\sigma\ge0$.

## Statement {#sec.statement}

Let $\mathcal B=[0.9495,0.9505]\times[1.99,2.01]$. Every $(r_-,r_c)\in\mathcal B$ gives a subextremal black hole with $\Lambda>0$ and $Q\ne0$.

```{=latex}
\begin{theorem}\label{thm.strip}
For every $(r_-,r_c)\in\mathcal B$ and every $l\ge0$, the only quasinormal mode with $\mathrm{Im}\,\omega\ge-\tfrac45\kappa_-$ is $\omega=0$, $l=0$. It is simple and its field is constant.
\end{theorem}
```

<!-- statement
id: thm-strip
label: PROVED
certificate: certificate/expected/SHA256SUMS.O2
-->

```{=latex}
\begin{corollary}\label{cor.h1}
Let $(r_-,r_c)\in\mathcal B$ and let $\phi$ solve $\Box_g\phi=0$ with smooth initial data as in Hintz and Vasy [HV]. Then $\phi$ lies in $H^{13/10}_{\mathrm{loc}}$, and in particular in $H^1_{\mathrm{loc}}$, up to and across the Cauchy horizon. So the linear scalar analogue of the Christodoulou formulation of strong cosmic censorship, for smooth data, fails on every black hole of the family.
\end{corollary}
```

<!-- statement
id: cor-h1
label: PROVED
-->

The two parameters $r_-$ and $r_c$ are dimensionless ratios to $r_+$. The remaining freedom is the overall scale, and rescaling the metric multiplies all frequencies and surface gravities by the same factor. The simple roots of $f$ depend smoothly on $(M,Q^2,\Lambda)$ and determine them, so the interior of $\mathcal B$ corresponds to an open set in the full three-parameter family of Reissner-Nordström-de Sitter black holes. On the box, $Q^2/M^2$ lies in $[1.0819,1.0858]$ and $\Lambda M^2$ in $[0.1788,0.1805]$.

Three points fix the scope of the corollary. The first is the formulation. Christodoulou's version [Chr] asks that generic solutions admit no extension with locally square integrable first derivatives. The stronger $C^0$ formulation asks for no continuous extension, and its linear analogue already fails at every subextremal parameter with $Q\ne0$, since [HV, Theorem 1.1] gives continuity there. The content of the corollary is therefore the Sobolev regularity. The second point is the class of data, which is smooth. For a slightly larger class of rough data, generic linear waves on every subextremal Reissner-Nordström-de Sitter black hole have infinite local energy at the Cauchy horizon [DSR], and the two statements are compatible. The third is the equation: the background is fixed and the wave is linear, so nothing is claimed about the coupled Einstein-Maxwell-scalar system.

## Bounds on the box {#sec.box}

The proof uses a few bounds that hold at every point of $\mathcal B$. Let $U=f/r^2$ and let $r_{\mathrm{ph}}=\tfrac12\big(3M+\sqrt{9M^2-8Q^2}\big)$ be the radius of the photon sphere, where $U$ has its maximum on $[1,r_c]$. Put $s_c=\sqrt{U(r_{\mathrm{ph}})}$ and
$$\gamma_0=\frac{s_c}{2}\sqrt{1-\frac{2Q^2}{r_{\mathrm{ph}}^2}} ,$$
the decay rate set by the trapped null geodesics. Table 1 lists the bounds. They are proved in exact rational interval arithmetic over a cover of $\mathcal B$ by 1600 cells.

| Quantity | Bound on the box |
|:---|:---|
| $\tfrac45\kappa_-/\kappa_+$ | at most $0.9246$ |
| $\tfrac45\kappa_-/\kappa_c$ | at most $0.1481$ |
| $rf_r$ on $[1,r_c]$ | between $-0.3101$ and $0.1694$ |
| $r_{\mathrm{ph}}$ | between $1.4261$ and $1.4417$ |
| $\gamma_0/\kappa_-$ | greater than $12/5$ |
| $42\kappa_+/(1.1\,s_c)$ | between $\sqrt{12}$ and $\sqrt{20}$ |

: Bounds valid at every point of the parameter box.

Because these bounds are uniform in $(r_-,r_c)$, the energy identities of the next section and the large-frequency arguments of Section \ref{sec.large} can use them at every black hole of the family.

# Modes outside the open strip {#sec.outside}

We first remove the upper half plane and the real axis by energy identities.

```{=latex}
\begin{lemma}\label{lem.outside}
Let $(r_-,r_c)\in\mathcal B$. There is no quasinormal mode with $\mathrm{Im}\,\omega>0$, none with real $\omega\ne0$, and at $\omega=0$ only $l=0$, $u=r$ up to scale.
\end{lemma}
```

<!-- statement
id: lem-outside
label: PROVED
-->

*Proof of Lemma \ref{lem.outside}.* If $\mathrm{Im}\,\omega>0$, then $u$ decays at both ends and
$$\int\big(|u'|^2+V|u|^2\big)\,dx=\omega^2\int|u|^2\,dx .$$
For $l\ge1$ Table 1 gives $\lambda^2+rf_r\ge2-0.3101>0$, so $V>0$. For $l=0$ we have $V=(f/r)'+(f/r)^2$, and the left side equals $\int|u'-(f/r)u|^2\,dx\ge0$. In both cases $\omega^2$ would be real and nonnegative, which is impossible.

For real $\omega\ne0$ the quantity $\mathrm{Im}(u'\bar u)$ is constant. It tends to $-\omega|u|^2$ at the left end and to $+\omega|u|^2$ at the right end, so both limits vanish and $u=0$.

For $\omega=0$ the solution $u$ is bounded and $u'\to0$ at both ends. The energy identity gives $u=0$ if $l\ge1$, and $u'=(f/r)u$ if $l=0$, so $u$ is a multiple of $r$ and the field $u/r$ is constant. $\square$

By Table 1 the damping $a\le\tfrac45\kappa_-$ is smaller than both $\kappa_+$ and $\kappa_c$. The two exponents at each horizon therefore never differ by a nonzero integer when $0<a\le\tfrac45\kappa_-$. The smooth solution at each horizon is unique up to scale and has no logarithm.

# Large angular momentum or large frequency {#sec.large}

This section reduces the unbounded part of the strip to finitely many inequalities. The reduction is exact, with no asymptotic error term left to estimate.

## Contour and identity {#sec.contour}

Let
$$w=\log\frac{r-1}{r_c-r},\qquad J=\frac{dx}{dw}=\frac{r^2}{(r_c-1)L(r-r_-)(r-r_0)} .$$
We continue to $w=t+ih(t)$ and set $q=J(1+ih')$. In the $w$ plane the singular points lie on $\mathrm{Im}\,w=\pi$ modulo $2\pi$. A contour is admissible if $|h|<\pi$ wherever the modulus of the local variable reaches that of the first singular point. Let $m(t)$ be complex and nonzero and $P(t)$ real, both piecewise smooth. The function $h$ is continuous and piecewise linear, so $q$ may jump at a corner. We require that $P$ and $G=m/(1+ih')$ be continuous. Then the bracket in (3.1) is continuous, since $m/q=G/J$, and there are no corner terms.

Along the contour $u_t=qu_x$ and $(u_x)_t=q(V-\omega^2)u$. Let $A=\mathrm{Re}(m/q^2)$, $B=\mathrm{Re}(m(V-\omega^2))$ and $c=(m/q)_t/q$. Away from the finitely many corners,
$$\begin{aligned}
\frac{d}{dt}\Big[\mathrm{Re}\Big(\frac{m}{q}u_x\bar u\Big)+P|u|^2\Big]
&=A|u_t|^2+\mathrm{Re}\big((c+2P)u_t\bar u\big)\\
&\quad+(B+P_t)|u|^2.
\end{aligned}\tag{3.1}$$

If $A>0$ and $B+P_t-|c+2P|^2/(4A)>0$, the bracket is strictly increasing unless $u=0$.

**Decay at the ends.** Near $r_+$ we have $x\sim w/(2\kappa_+)$, and $|e^{-i\omega x}|$ equals $\exp\big((\sigma h-at)/(2\kappa_+)\big)$ up to constants. If $h=kt$ as $t\to-\infty$, the solution decays exactly when $k>a/\sigma$. The same holds at $r_c$. The program checks this slope condition in every region of this section, so the bracket tends to $0$ at each horizon end.

## Uniformity in the angular momentum {#sec.uniform}

Put $U=f/r^2$, $X=\lambda^2/\sigma^2$, $d=1/\sigma$ and $P=\sigma P_1$. After division by $\sigma^2$ the positivity condition reads $g>0$ with
$$g\ge g_0+\min\big(0,\;d_0(N_1+d_0\min(N_2,0))\big),\qquad 0<d\le d_0 .$$
Here
$$\begin{aligned}
g_0&=\mathrm{Re}\big((XU-1)m\big)-\frac{P_1^2}{A},\\
N_1&=(P_1)_t-2a\,\mathrm{Im}\,m-\frac{P_1\,\mathrm{Re}(c)}{A},\\
N_2&=\mathrm{Re}(mU_2)+a^2\,\mathrm{Re}\,m-\frac{|c|^2}{4A},
\end{aligned}$$
and $U_2=ff_r/r$. A finite cover in the single variable $X$ therefore treats infinitely many $l$ and all large $\sigma$.

## Regions C1, C2 and C3 {#sec.regions}

Let $s=\sigma/\lambda$, and recall the photon sphere $r_{\mathrm{ph}}$ and the critical value $s_c$ from Section \ref{sec.box}. Three regions are treated with (3.1).

**Region C1** ($l\ge4$, $0.7s_c\le s\le1.1s_c$). Two half contours start at the photon sphere with $h(0)=0$. They have a common slope and a common value of the multiplier there, so they join to one contour. Near $r_{\mathrm{ph}}$ we take $m=i$. At the critical value $s=s_c$ the leading term $g_0$ has a double zero, which is divided out exactly by means of
$$U-s_c^2=\frac{(r-r_{\mathrm{ph}})^2\,(K_2r^2+K_1r+K_0)}{r^4},$$
where $K_2=-(L+s_c^2)$, $K_1=2r_{\mathrm{ph}}K_2$ and $K_0=Q^2/r_{\mathrm{ph}}^2$. The bracket in (3.1) tends to $0$ at both horizons and yet increases, so $u=0$.

**Region C2** (all $l\ge0$, $s\ge1.1s_c$, $\sigma\ge42\kappa_+$). The contour has the same form, and the same argument gives $u=0$. For $l=0$ only the condition on $\sigma$ applies.

**Region C3** ($l\ge4$, $s\le0.7s_c$). We use two half contours, one from each horizon, each ending on the real axis inside the potential barrier. The left one is used for $\sigma\ge3\kappa_+$ and the right one for $\sigma\ge20\kappa_+$. At the real end $P=0$ and $m/q>0$. Integrating (3.1) from the horizon gives $\mathrm{Re}(u_y\bar u)>0$, where $y$ points away from the horizon. The following lemma then applies.

```{=latex}
\begin{lemma}[barrier]\label{lem.barrier}
Let $x_L\le x_R$ with $\mathrm{Re}(u'\bar u)>0$ at $x_L$, $\mathrm{Re}(u'\bar u)<0$ at $x_R$, and $V\ge\sigma^2-a^2$ between them. Then no such solution $u$ of (1.1) exists.
\end{lemma}
```

<!-- statement
id: lem-barrier
label: PROVED
-->

*Proof of Lemma \ref{lem.barrier}.* We have $(\mathrm{Re}(u'\bar u))'=|u'|^2+(V-\mathrm{Re}\,\omega^2)|u|^2\ge0$, so $\mathrm{Re}(u'\bar u)$ cannot pass from a positive to a negative value. $\square$

To check the hypothesis on $V$ we use $V\ge (f/r^2)(\lambda^2-0.3101)$ from Table 1. The derivative of $f/r^2$ vanishes exactly when $r^2-3Mr+2Q^2=0$, which has one root in $[1,r_c]$. So $f/r^2$ increases and then decreases, and its values at the two end points bound it from below.

The end points are in the right order. Every left half contour ends where $(r-1)/(r_c-r)\le1.2$ and every right one where $(r-1)/(r_c-r)\ge1.2$.

# Bounded frequency {#sec.bounded}

What remains is a bounded range of $\sigma$. For $l\ge4$ the angular momentum is still unbounded and is again treated uniformly.

## Tubes from the horizons {#sec.tubes}

Let $y=x$ at the left horizon and $y=-x$ at the right one, and put $F=u_y/u$, so that $F_y=V-\omega^2-F^2$. Take a tile of $\mathcal B$ and a box of frequencies. We enclose $F$, for the solution smooth at the horizon and for all parameters in the tile and all $\omega$ in the box, by a disc around an approximate centre. We call the family of discs along the interval a tube. Let $\tau=+1$ on the left and $\tau=-1$ on the right, and $t=\log E$ with $E$ the local horizon variable. For $l\ge1$ we write $F=-i\omega+fp$, and then
$$p_t=J\left[\frac{\lambda^2}{r^2}+\frac{f_r}{r}-(\tau f_r-2i\omega)p-fp^2\right].\tag{4.1}$$

**Start.** On the first cell $[0,E_0]$ the smooth solution takes the horizon value of the linear part. A trial disc about the approximate centre $p_0$ may have any radius $\rho\ge|p_0-p_h|$, with $p_h$ the horizon value, for which $\delta+\mu\rho+b\rho^2<0$. Here $\delta$, $\mu$ and $b$ are the constant, linear and quadratic coefficients of the error inequality below. The equality $|p_0-p_h|=\rho$ cannot occur, because the horizon value satisfies the error relation with zero derivative, contradicting the strict inequality. So the solution starts strictly inside. On the boundary of the disc the field points strictly inward along the flow away from the horizon, using $a<\kappa_h$, the surface gravity of that horizon. Hence the solution never leaves.

**Continuation.** On a cell of length $\Delta$ the error $e$ satisfies $|e|_t\le\delta+\mu|e|+b|e|^2$. Given a trial radius $\rho$ we replace $b|e|^2$ by $b\min(|e|,\rho)^2$. The solution of the modified scalar equation is at most $R\max(1,e^{\mu\Delta})+\eta\Delta\max\big(1,(e^{\mu\Delta}-1)/(\mu\Delta)\big)$, where $R$ is the radius at the start of the cell and $\eta=\delta+b\rho^2$. If this is at most $\rho$, the modification is never active and the bound holds for the true error.

## Large angular momentum at low frequency {#sec.lowfreq}

**Region C4** ($l\ge4$, with $\sigma\le3\kappa_+$ on the left and $\sigma\le20\kappa_+$ on the right). Put $\varepsilon=\kappa_+/\lambda^2$ and $E=\varepsilon e^t$. The rescaled equation is regular as $\varepsilon\to0$. The values $l=4,\dots,19$ are treated one by one. All $l\ge20$ are treated together by a cover of $0\le1/\lambda^2\le1/420$ with eight intervals. The tubes give $\mathrm{Re}\,F>0$ at $t=2.3$ on the left and at $t=5.4$ on the right, with $V>\sigma^2$ at these points.

Since $\varepsilon\le0.0006$, the left point lies where $(r-1)/(r_c-r)<1.2$ and the right point where $(r-1)/(r_c-r)>1.2$. A left half from C3 or C4 can therefore be combined with a right half from C3 or C4, and Lemma \ref{lem.barrier} excludes a mode in all four cases.

## Small angular momentum {#sec.smalll}

**Region C5** ($l\le3$, $0\le\sigma\le42\kappa_+$). Both tubes are continued to one matching point. For $l\ge1$ a mode gives
$$W=F_L+F_R=f(p_L+p_R)-2i\omega=0 .$$
For $l=0$ we write $F=-i\omega+\tau f/r+\omega fp$. The terms $\tau f/r$ cancel and
$$W=\omega\,\big[f(p_L+p_R)-2i\big].$$
The computation bounds $W$ for $l\ge1$, and the bracket for $l=0$, away from $0$. So $\omega=0$ is the only zero for $l=0$, and it is simple.

**Why a zero of $W$ is a mode, with multiplicity.** Let $u_L$ and $u_R$ be smooth at the two horizons. The tubes are bounded discs, so $F_L$ and $F_R$ are finite at the matching point and $u_L$, $u_R$ are nonzero there. The two solutions may be chosen holomorphic in $\omega$ near any point of the strip, since $a<\kappa_+$ and $a<\kappa_c$ exclude the exceptional exponents. Their Wronskian equals $-u_Lu_RW$ at the matching point. Hence the zeros of $W$ are the quasinormal modes, with the same order.

The radial Green function is $u_Lu_R$ divided by the Wronskian, so a simple zero gives a simple pole of the resolvent. At $\omega=0$, $l=0$ this agrees with [HV, Lemma 2.14], which gives a pole of order 1 and rank 1 with constant states. Every box is excluded directly, so no contour count is needed.

## Coverage {#sec.coverage}

If $\omega$ is a mode, so is $-\bar\omega$, by conjugation of (1.1). It is therefore enough to treat $\sigma\ge0$.

For $l\le3$ the range $\sigma\le42\kappa_+$ is region C5. Larger $\sigma$ belongs to C2, because $42\kappa_+>1.1s_c\sqrt{12}\ge1.1s_c\lambda$ by Table 1.

For $l\ge4$ the range $s\ge1.1s_c$ belongs to C2, because $1.1s_c\lambda\ge1.1s_c\sqrt{20}>42\kappa_+$. The range $0.7s_c\le s\le1.1s_c$ is C1. For $s\le0.7s_c$ a left half and a right half are available at every $\sigma\ge0$, each from C3 or C4, and Lemma \ref{lem.barrier} applies.

*Proof of Theorem \ref{thm.strip}.* Lemma \ref{lem.outside} gives the upper half plane, the real axis and the point $\omega=0$, where the field is constant. The regions above cover the rest of the strip, and Computation 5.1 below excludes a mode in each of them. Section \ref{sec.smalll} shows that the mode at $\omega=0$ is simple. $\square$

# The computation {#sec.computation}

The inequalities of Sections \ref{sec.large} and \ref{sec.bounded} are verified by one C99 program in interval arithmetic. The box $\mathcal B$ is cut into tiles, separately for each part of the argument.

## Certified inequalities {#sec.certified}

**Computation 5.1.** *For every $(r_-,r_c)\in\mathcal B$ and every $a\in[0,\tfrac45\kappa_-]$ the inequalities used in regions C1 to C5 hold, with the margins in Table 2.*

| Part | Range | Tiles | Boxes | Smallest margin |
|:--|:----------|---:|---:|---:|
| C1 | $l\ge4$, $0.7s_c\le s\le1.1s_c$ | 8 | 8 | $0.00858$ |
| C2 | all $l$, $s\ge1.1s_c$, $\sigma\ge42\kappa_+$ | 8 | 16 | $0.0146$ |
| C3 | $l\ge4$, $s\le0.7s_c$ | 8 | 224 | $0.0141$ |
| C4 | $l\ge4$, $\sigma\le3\kappa_+$ or $\sigma\le20\kappa_+$ | 8 | 27,579 | $0.000546$ |
| C5 | $l=0$, $\sigma\le42\kappa_+$ | 50 | 2,134 | $0.00184$ |
| C5 | $l=1$, $\sigma\le42\kappa_+$ | 50 | 17,629 | $0.00130$ |
| C5 | $l=2$, $\sigma\le42\kappa_+$ | 50 | 63,786 | $0.000664$ |
| C5 | $l=3$, $\sigma\le42\kappa_+$ | 200 | 449,275 | $0.0000448$ |
| Total | the whole strip | 382 | 560,651 | |

: The parts of the computation. Every tile passes, and every margin is a certified positive lower bound.

The margin is the smallest certified lower bound of the quantity that has to be positive. In C1 to C3 it is the normalised positivity condition. In C4 it is $\mathrm{Re}\,F$ or $V-\sigma^2$. In C5 it is the distance of $W$, or of the bracket for $l=0$, from zero. Margins of different parts measure different quantities and are not comparable.

## Interval verification {#sec.replay}

The program computes with intervals in units of $\kappa_+$. It rounds upward throughout and stores an interval as a pair, minus the lower end and the upper end. The exponential is an interval Taylor series with an explicit remainder, and square roots are enclosed by testing squares. The ends of each tile are rounded outward, so the tiles cover $\mathcal B$ with no gaps. A box that fails is halved, and the run counts only accepted boxes.

All 382 tiles pass, with no failed tile and no undecided one. The program was compiled at two optimisation levels, and the outputs are identical byte for byte on all 382 tiles. A disassembly of both builds contains no fused multiply-add, no hardware square root and no extended-precision instruction, so every rounded operation is a directed double-precision one.

The theorem rests on the written proofs of Sections \ref{sec.outside} to \ref{sec.horizon} together with this computation. It is not formalised in Lean, because Mathlib has neither the microlocal analysis behind [HV] nor a verified interval integrator for complex Riccati equations. The evidence in its place is the pair of identical interval runs and the independent check of Section \ref{sec.floating}.

## File hashes {#sec.hashes}

The SHA-256 hashes below identify the program, the list of tiles, the list of output hashes and the check of Table 1. The names in the block are relative to `certificate/`.

```text
04142ce697d00ac8a5150edd19adadfa
ef0c89df689de68ce7ecaa207d94594e   cert_rnds_scc_box.c
6cb2a9d459595ebc4dcca53e180e7234
57a8296765de62fd48b4d89b5d31178c   box_tiles.txt
150bdc668c84b2e8ab342f9355b928b4
96e7f8e804d04f6e4ccb308685b18dc0   expected/SHA256SUMS.O2
4d98af3360a98c8d5437dfa694c36994
efe9d7c2b9b3ad4224a9dd1cb3b98553   exact/box_constants.py
```

Each hash is broken over two lines. The list of output hashes is the same at both optimisation levels.

## Checks in floating point {#sec.floating}

A second program, which shares no code with the first, computes the modes by Chebyshev collocation. It solves the quadratic eigenvalue problem for (1.1) at two resolutions and keeps the values on which they agree. We ran it at 21 points of $\mathcal B$: the corners, the midpoints of the edges, the centre and twelve interior points.

![Left: computed modes with $l\le3$ at 21 points of the box, with the strip of Theorem \ref{thm.strip} shaded. The dashed line marks the threshold $\tfrac12$ and the dotted line the depth $\tfrac35$ of [N]. Right: the depth of the lowest nonzero mode at the 21 points against $r_-/r_+$, compared with the three depths.](figures/plane.png){#fig.plane width=100%}

<!-- audio-description
Two panels. The left panel is the complex frequency plane in units of the surface gravity of the Cauchy horizon. A shaded strip runs from depth zero to depth four fifths and contains only the point at the origin. A dashed line at depth one half and a dotted line at depth three fifths lie inside the strip. The computed modes for angular momentum zero to three lie below it, the highest at depth about 0.9 on the imaginary axis and the others near depth 2.5. The right panel plots depth against the inner radius. The lowest nonzero mode at 21 parameter points stays just below 0.9, under the certified depth of four fifths on the whole box and the depth of three fifths at one point.
-->

The lowest nonzero mode always has $l=0$ and lies at depth between $0.8982\kappa_-$ and $0.9011\kappa_-$. This is numerical evidence and not part of the proof. It is consistent with Theorem \ref{thm.strip}, and it shows that little room is left below $\tfrac45\kappa_-$.

| $l$ | $\lvert\mathrm{Re}\,\omega\rvert/\kappa_-$ | $-\mathrm{Im}\,\omega/\kappa_-$ |
|---:|------:|------:|
| 0 | 0 | 0 |
| 0 | 0 | 0.8997 |
| 0 | 0 | 1.8120 |
| 1 | 12.48 | 2.5660 |
| 2 | 21.82 | 2.5460 |
| 3 | 30.94 | 2.5412 |

: Computed modes at $(r_-,r_c)=(0.95,2)$, in floating point.

Figure 2 places these values beside the three depths $\tfrac12$, $\tfrac35$ and $\tfrac45$.

# From the strip to the Cauchy horizon {#sec.horizon}

Theorem \ref{thm.strip} concerns frequencies. The regularity of waves follows from it by a theorem of Hintz and Vasy.

## The regularity theorem {#sec.regularity}

The theorem used here is [HV, Theorem 1.1], proved there as Theorem 2.24. It concerns a non-degenerate Reissner-Nordström-de Sitter spacetime with nonzero charge. For smooth initial data it gives $\phi=\phi_0+\phi'$ with $\phi_0$ constant and $\phi'$ in $e^{-\alpha t_0}H^{1/2+\alpha/\kappa_--0}$ near the Cauchy horizon. Here $\alpha$ is any positive number below the spectral gap $\alpha_0$, the infimum of $-\mathrm{Im}\,\omega$ over nonzero resonances. Table 4 lists the hypotheses and where each one is checked.

| Hypothesis | Check |
|:-----------------|:--------------------|
| $\Lambda>0$, $M>0$, $Q\ne0$ | the explicit formulas of Section \ref{sec.setting} |
| $f$ has exactly three positive roots, all simple | the roots are $r_-$, $1$ and $r_c$ |
| Smooth initial data | assumed in Corollary \ref{cor.h1} |
| Normalisation of $\kappa_-$ | [HV, (2.27)] has $\beta_1=2/\lvert f_r(r_-)\rvert=1/\kappa_-$, as here |
| Normalisation of the frequency | $e^{-i\omega t}$ with the same $t$, also as in [CCDHJ] |
| Resonances are the modes defined here | smooth across $r_+$ and $r_c$, with no exceptional exponent in the strip |
| $\alpha_0>\tfrac45\kappa_-$ strictly | Section \ref{sec.gap} |

: Hypotheses of the theorem of Hintz and Vasy on the box.

The extended operator in [HV] can have further states. By [HV, Lemma 2.14] they are supported in an artificial region beyond the Cauchy horizon and do not affect $\phi$ near it.

## The strict gap {#sec.gap}

The high-frequency behaviour of resonances is governed by the trapped null geodesics at the photon sphere, as shown for spherical black holes by Sá Barreto and Zworski [SBZ] and in the microlocal framework of Vasy [V]. For every $\epsilon>0$ only finitely many resonances lie above the line $\mathrm{Im}\,\omega=-\gamma_0+\epsilon$ [HV]. By Table 1, $\gamma_0>\tfrac{12}5\kappa_-$ on the whole box.

*Proof of Corollary \ref{cor.h1}.* Theorem \ref{thm.strip} leaves no nonzero resonance with $\mathrm{Im}\,\omega\ge-\tfrac45\kappa_-$. Only finitely many resonances lie between this line and $\mathrm{Im}\,\omega=-2\kappa_-$, so they cannot accumulate on it, and $\alpha_0>\tfrac45\kappa_-$. Choose $\alpha$ strictly between $\tfrac45\kappa_-$ and $\alpha_0$. Then $\tfrac12+\alpha/\kappa_->\tfrac{13}{10}$, and the arbitrarily small loss in the regularity theorem still leaves $\phi'$ in $H^{13/10}_{\mathrm{loc}}$, which is contained in $H^1_{\mathrm{loc}}$. The constant $\phi_0$ is smooth. $\square$

# Related work and prior art {#sec.related}

**Certified gaps.** The closest result is that of Neko2333OWO [N], published on Zenodo on 16 November 2026. It proves a spectral gap of $\tfrac35\kappa_-$ for the black hole $(r_-,r_+,r_c)=(\tfrac{19}{20},1,2)$ by a computation in ball arithmetic, and deduces the failure of linear strong cosmic censorship there. It is the first certified gap above $\tfrac12\kappa_-$ that we know of, and priority for a rigorous result at an explicit black hole belongs to it. That black hole is the centre of the box $\mathcal B$. The present theorem contains the statement at that point and extends it in two strict ways: from one point to an explicit two-parameter family, with no fine-tuning of the parameters, and from depth $\tfrac35\kappa_-$ to depth $\tfrac45\kappa_-$. The proof given here is separate, with its own contours, its own program and a different interval arithmetic.

**Certified single modes.** Garman [G] encloses individual purely damped modes of Reissner-Nordström-de Sitter in small certified intervals, for coupled gravitational and electromagnetic perturbations and for a scalar mode with $l=1$ on a rectangle of parameters. Such an enclosure bounds the spectral gap from above. It does not exclude other modes, so it is complementary to Theorem \ref{thm.strip}, which bounds the gap from below.

**Regularity and numerical gaps.** Hintz and Vasy [HV] prove the regularity theorem used in Section \ref{sec.horizon}, which turns a gap into smoothness at the Cauchy horizon. Cardoso, Costa, Destounis, Hintz and Jansen [CCDHJ] compute the gap numerically across the Reissner-Nordström-de Sitter family and find $\alpha_0/\kappa_->\tfrac12$ near extremality; the physical conclusion is theirs. Costa and Franzen [CF] bound a local energy up to the Cauchy horizon from an assumed exponential decay rate, which is a second route from decay to regularity.

**Other fields, data and black holes.** Dias, Eperon, Reall and Santos [DERS] treat Kerr-de Sitter and find modes that decay slowly enough to respect the conjecture at every non-extremal parameter. The coupled gravitational and electromagnetic perturbations of Reissner-Nordström-de Sitter show a stronger violation for smooth data [DRS], and [MTWZZ] treats a charged scalar. Dafermos and Shlapentokh-Rothman [DSR] prove that for generic data in a slightly rougher class the local energy blows up at the Cauchy horizon, for all subextremal parameters. Corollary \ref{cor.h1} concerns smooth data and is compatible with this.

**Location of quasinormal modes.** Exponential decay for Kerr-de Sitter black holes was proved by Dyatlov, first with the quasinormal modes themselves [D1] and then beyond the event horizons [D2]. Hintz and Xie [HX] prove convergence of the modes of small Schwarzschild-de Sitter black holes in bounded sets for fixed $l$, and Hintz [H] proves mode stability for Kerr-de Sitter black holes when $\Lambda M^2$ is small, away from extremality. Hintz [H2] locates the modes of size comparable to the surface gravity of the Cauchy horizon for near-extremal Reissner-Nordström-de Sitter. Zero-damped modes of nearly extremal black holes are constructed in [J], and modes of extremal Reissner-Nordström are studied in [GW]. Arrigoni and Dusson [AD] give a numerical method for resonances with application to Reissner-Nordström-de Sitter.

**Search.** On 22 and 23 December 2026 we searched arXiv, OpenAlex, Crossref, Zenodo, DataCite and GitHub for certified or rigorous spectral gaps on Reissner-Nordström-de Sitter black holes. We found [N] and no other rigorous gap above $\tfrac12\kappa_-$, and no such result on an open set of parameters.

# Concluding remarks {#sec.conclusion}

Theorem \ref{thm.strip} determines all quasinormal modes of depth at most $\tfrac45\kappa_-$ for an explicit open family of Reissner-Nordström-de Sitter black holes, for all angular momenta at once: there is the constant mode, it is simple, and there is nothing else. Corollary \ref{cor.h1} draws the consequence. On every black hole of the family, linear scalar waves with smooth initial data cross the Cauchy horizon with regularity $H^{13/10}_{\mathrm{loc}}$, above the $H^1_{\mathrm{loc}}$ threshold of the Christodoulou formulation. The failure of the linear scalar form of strong cosmic censorship for smooth data is therefore a stable phenomenon, which persists under perturbation of the mass, the charge and the cosmological constant.

The proof divides the strip by frequency and angular momentum. Away from low frequencies, an identity along a complex contour either gives a strictly increasing quantity or, when the frequency is small compared with the angular momentum, places the solution inside a potential barrier where no mode fits. At low frequency and large angular momentum the same barrier argument applies. For $l\le3$ at bounded frequency, certified discs enclose the logarithmic derivatives of the two horizon solutions and keep their Wronskian away from zero. Uniformity in the angular momentum is built into the inequalities, so finitely many of them cover every mode.

The analysis of Hintz and Vasy [HV] reduced the regularity question to a spectral gap, the computations of Cardoso, Costa, Destounis, Hintz and Jansen [CCDHJ] showed where a large gap should be found, and the result of Neko2333OWO [N] established one rigorously at a single black hole. The present paper contributes a proof on a two-parameter box with a gap one third deeper, by a computation short enough to be repeated on one machine.

# Code and data {#sec.code .unnumbered}

The computation is contained in the folder `certificate/`. File names in this section are relative to the folder that holds this paper. The C99 source is `certificate/cert_rnds_scc_box.c`, and `certificate/box_tiles.txt` lists the 382 tiles. The recorded output hashes and the two disassembly audits are in `certificate/expected/`. The exact check of Table 1 is `certificate/exact/box_constants.py`, and the floating-point script is `certificate/chebyshev/box_modes.py`. The code and data are archived at https://github.com/mik-tf/rnds-strong-cosmic-censorship (DOI: 10.5281/zenodo.25582453).

Inside `certificate/`, the command `make fast` runs the exact check of Table 1 and one tile of each of the eight parts at both optimisation levels, and compares the outputs with the record. It takes about a minute with 8 processes, and it checks the set-up on 8 of the 382 tiles, not the theorem. The command `make full` checks that the tiles cover the box and every frequency region, runs all 382 tiles at both levels, compares every output with the record and repeats the disassembly audit. This is the run that Theorem \ref{thm.strip} rests on. It took 20 minutes with 28 processes on a 2.0 GHz Intel Xeon processor. The command `make chebyshev` repeats the floating-point comparison at 21 points, and `make sums` checks the hashes of the files.

The program is compiled with the options `-std=c99 -ffp-contract=off -frounding-math` and `-fno-fast-math -mno-fma -fno-builtin`. The recorded outputs were produced with gcc 15.2.0 on x86-64, and a second complete run on a Xeon machine with the same compiler version gave the same bytes. Disassembly of both builds shows no fused multiply-add, no hardware square root and no x87 instruction. The program uses the mathematical library for `fesetround` and `fegetround` only. The decimal tile bounds are read by `strtod` of the C library, which rounds in the current direction in the GNU C library used here.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Peter Hintz and András Vasy, whose analysis of linear waves near the Cauchy horizon in *Analysis of linear waves near the Cauchy horizon of cosmological black holes*, Journal of Mathematical Physics 58 [HV], is the starting point of the extension result of this paper. We also acknowledge Neko2333OWO, whose certified gap at $(19/20,1,2)$ [N] is the first result of this kind and lies inside the family treated here.

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic), Gemini (Google) and Grok (xAI) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, literature search and drafting.

# References {#sec.references .unnumbered}

[AD] V. Arrigoni, G. Dusson, *Computing resonances of perturbed Schrödinger equations: Application to Reissner-Nordström-de Sitter black holes*, preprint (2026), [arXiv:2606.18770](https://arxiv.org/abs/2606.18770).

[CCDHJ] V. Cardoso, J. L. Costa, K. Destounis, P. Hintz, A. Jansen, *Quasinormal modes and strong cosmic censorship*, Phys. Rev. Lett. 120 (2018), 031103, [arXiv:1711.10502](https://arxiv.org/abs/1711.10502).

[Chr] D. Christodoulou, *The formation of black holes in general relativity*, EMS Monographs in Mathematics, European Mathematical Society, Zürich (2009), [arXiv:0805.3880](https://arxiv.org/abs/0805.3880).

[CF] J. L. Costa, A. T. Franzen, *Bounded energy waves on the black hole interior of Reissner-Nordström-de Sitter*, Ann. Henri Poincaré 18 (2017), 3371-3398, [arXiv:1607.01018](https://arxiv.org/abs/1607.01018).

[DSR] M. Dafermos, Y. Shlapentokh-Rothman, *Rough initial data and the strength of the blue-shift instability on cosmological black holes with $\Lambda>0$*, Class. Quantum Grav. 35 (2018), 195010, [arXiv:1805.08764](https://arxiv.org/abs/1805.08764).

[DERS] O. J. C. Dias, F. C. Eperon, H. S. Reall, J. E. Santos, *Strong cosmic censorship in de Sitter space*, Phys. Rev. D 97 (2018), 104060, [arXiv:1801.09694](https://arxiv.org/abs/1801.09694).

[DRS] O. J. C. Dias, H. S. Reall, J. E. Santos, *Strong cosmic censorship: taking the rough with the smooth*, J. High Energy Phys. 2018, no. 10, 001, [arXiv:1808.02895](https://arxiv.org/abs/1808.02895).

[D1] S. Dyatlov, *Quasi-normal modes and exponential energy decay for the Kerr-de Sitter black hole*, Comm. Math. Phys. 306 (2011), 119-163, [arXiv:1003.6128](https://arxiv.org/abs/1003.6128).

[D2] S. Dyatlov, *Exponential energy decay for Kerr-de Sitter black holes beyond event horizons*, Math. Res. Lett. 18 (2011), 1023-1035, [arXiv:1010.5201](https://arxiv.org/abs/1010.5201).

[G] D. Garman, *Exact coupled gravito-electromagnetic ($\Phi_\pm$) purely damped quasinormal modes and strong cosmic censorship on Reissner-Nordström-de Sitter black holes*, with accompanying archive, Zenodo (2026), <https://doi.org/10.5281/zenodo.24699726>.

[GW] D. Gajic, C. Warnick, *Quasinormal modes in extremal Reissner-Nordström spacetimes*, Comm. Math. Phys. 385 (2021), 1395-1498, [arXiv:1910.08479](https://arxiv.org/abs/1910.08479).

[H] P. Hintz, *Mode stability and shallow quasinormal modes of Kerr-de Sitter black holes away from extremality*, J. Eur. Math. Soc. 27 (2025), no. 12, 4891-4996, [arXiv:2112.14431](https://arxiv.org/abs/2112.14431).

[H2] P. Hintz, *Quasinormal modes of near-extremal Reissner-Nordström-de Sitter spacetimes*, preprint (2025), [arXiv:2504.01734](https://arxiv.org/abs/2504.01734).

[HV] P. Hintz, A. Vasy, *Analysis of linear waves near the Cauchy horizon of cosmological black holes*, J. Math. Phys. 58 (2017), 081509, [arXiv:1512.08004](https://arxiv.org/abs/1512.08004).

[HX] P. Hintz, Y. Xie, *Quasinormal modes of small Schwarzschild-de Sitter black holes*, J. Math. Phys. 63 (2022), 011509, [arXiv:2105.02347](https://arxiv.org/abs/2105.02347).

[J] J. Joykutty, *Existence of zero-damped quasinormal frequencies for nearly extremal black holes*, Ann. Henri Poincaré 23 (2022), 4343-4390, [arXiv:2112.05669](https://arxiv.org/abs/2112.05669).

[MTWZZ] Y. Mo, Y. Tian, B. Wang, H. Zhang, Z. Zhong, *Strong cosmic censorship for the massless charged scalar field in the Reissner-Nordström-de Sitter spacetime*, Phys. Rev. D 98 (2018), 124025, [arXiv:1808.03635](https://arxiv.org/abs/1808.03635).

[N] Neko2333OWO, *A certified spectral gap and the failure of strong cosmic censorship for linear waves on an explicit Reissner-Nordström-de Sitter black hole*, Zenodo (2026), <https://doi.org/10.5281/zenodo.24285821>.

[SBZ] A. Sá Barreto, M. Zworski, *Distribution of resonances for spherical black holes*, Math. Res. Lett. 4 (1997), 103-121, <https://doi.org/10.4310/MRL.1997.v4.n1.a10>.

[V] A. Vasy, S. Dyatlov, *Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces*, Invent. Math. 194 (2013), 381-513, [arXiv:1012.4391](https://arxiv.org/abs/1012.4391) (with an appendix by S. Dyatlov).

# Version history {#sec.history .unnumbered}

**Version 1.0.2 (24 December 2026).** Updated `PROVENANCE.md` to record the full commit hash (`7579e4701fa1a096862eee072695024eae2c016e`), and added this version history. No theorem, constant, certificate or threshold changed.

**Version 1.0.1 (23 December 2026).** Stamped the Zenodo concept DOI (`10.5281/zenodo.25582453`) on the manuscript, companion introduction and release metadata after the initial public release.
