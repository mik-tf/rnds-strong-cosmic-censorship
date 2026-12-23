---
title: 'Can a charged black hole hide its own breakdown? An introduction to linear strong cosmic censorship'
description: "An introduction, almost without equations, to a computer-assisted theorem on linear waves around a family of charged black holes in an expanding universe."
author: "Michaël Perreault"
date: "2026-12-23"
format: "article"
toc: false
mainfont: "Latin Modern Roman"
monofont: "Latin Modern Mono"
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Can a charged black hole hide its own breakdown?"
---

**Abstract.** A charged black hole has a second, inner horizon, beyond which the past no longer determines the future. Whether small disturbances destroy that horizon depends on how fast they fade outside the black hole. This introduction explains, almost without equations, how a computer-assisted proof bounds that rate for a whole family of charged black holes in an expanding universe, and why the bound lets waves cross the inner horizon with finite energy. It accompanies the research paper *A quasinormal-mode free strip and linear scalar strong cosmic censorship on an open family of Reissner-Nordström-de Sitter black holes*.

**Keywords.** black holes; strong cosmic censorship; quasinormal modes; computer-assisted proof; introductory text.

*Version 1.0.1, 2026-12-23. DOI: [10.5281/zenodo.25582453](https://doi.org/10.5281/zenodo.25582453). CC BY 4.0.*

# A horizon behind the horizon {#sec.horizon .unnumbered}

A black hole is surrounded by an event horizon. Whatever crosses it cannot come back. If the black hole carries electric charge, there is a second surface inside, called the **Cauchy horizon**.

The Cauchy horizon marks the end of prediction. Up to it, the state of the world at one time determines everything that follows. Beyond it, Einstein's equations no longer say what happens, because influences can arrive that no earlier state accounts for.

Roger Penrose proposed that nature avoids this problem [Pen]. In reality a black hole is never perfectly quiet. Light and gravitational waves keep falling in, and near the Cauchy horizon they should grow so violently that spacetime cannot be continued past it in any useful sense. This idea is called **strong cosmic censorship**. It says that the place where prediction would fail is never reached.

# Two effects in competition {#sec.competition .unnumbered}

Two effects decide the matter, and they work against each other.

The first is **blueshift**. A wave that falls in late is squeezed and gains energy as it approaches the Cauchy horizon. The strength of this effect is a number called the surface gravity of the Cauchy horizon, written $\kappa_-$.

The second is **decay**. Outside the black hole, disturbances fade with time. In an expanding universe they fade exponentially, at some rate $\alpha$, since waves escape both into the black hole and out through the cosmological horizon, the distance beyond which the expansion carries everything away. The larger $\alpha$ is, the less is left to be amplified.

Demetrios Christodoulou gave the question a precise form [Chr]: does the energy of the wave stay finite at the Cauchy horizon? For smooth waves the answer depends on the ratio of the two numbers, and the dividing line is
$$\frac{\alpha}{\kappa_-}=\frac12 .$$
Above one half, decay wins. The energy stays finite, and the wave passes through the horizon. Censorship in this form then fails.

# The ringing of a black hole {#sec.ringing .unnumbered}

A black hole that is disturbed rings like a bell. Its tones are called **quasinormal modes**. Each tone has a pitch and a rate at which it fades. After a long time only the tone that fades most slowly is left, and it sets the rate $\alpha$.

In 2018 Cardoso, Costa, Destounis, Hintz and Jansen computed these tones for charged black holes in an expanding universe [CCDHJ]. Close to the largest possible charge they found ratios above one half. This was strong evidence that censorship can fail there.

A numerical search can miss a tone, however. To be sure of the slowest one, it must be proved that no slower one exists.

# What the paper proves {#sec.result .unnumbered}

The first proof of this kind was given in November 2026 by the author who signs as Neko2333OWO [N]. It treats one explicit black hole, with horizons at $19/20$, $1$ and $2$, and shows that every tone fades at a rate of more than $\tfrac35\kappa_-$. That is already enough to cross the dividing line.

The research paper extends this result in two directions at once. It treats a whole family of black holes: the inner horizon may lie anywhere between $0.9495$ and $0.9505$ times the radius of the event horizon, and the cosmological horizon anywhere between $1.99$ and $2.01$ times that radius. The black hole of [N] lies in the middle of this family. The paper also proves a stronger bound on the fading rate.

**The theorem.** For every black hole in the family, every tone except the constant fades at a rate of more than $\tfrac45\kappa_-$. The constant is a wave with the same value everywhere. It does not fade, but it also has nothing to amplify.

Since $\tfrac45$ is larger than $\tfrac12$, decay wins on the whole family. A theorem of Hintz and Vasy [HV] turns decay outside the black hole into smoothness inside. It follows that smooth linear waves reach the Cauchy horizon with finite energy and can be continued across it.

![The tones of the black hole in the middle of the family. The shaded strip contains no tone except the constant, and the theorem proves this for every black hole in the family. The crosses are computed tones, shown for orientation.](figures/strip.png){#fig.strip width=80%}

<!-- audio-description
The picture shows pitch from left to right and fading rate from top to bottom, with faster fading lower down. A shaded strip runs across the top, down to four fifths of the surface gravity of the Cauchy horizon. A dashed line inside it marks one half, the rate that is needed. The only tone in the strip is the constant, a dot at the top centre. All other tones are crosses below the strip, and the slowest of them lies just under its lower edge.
-->

The figure also shows how little room is left. The slowest computed tone fades at about $0.90\,\kappa_-$, not far below the strip.

# How to exclude infinitely many tones {#sec.method .unnumbered}

A tone can have any pitch, and its pattern over the sphere can be as fine as one likes. So there are infinitely many cases, and a computer can only check finitely many. The proof therefore has two parts.

For high pitch, or for a very fine pattern, one argument covers all cases. Suppose that a slowly fading tone existed. One can follow a certain quantity along a path between the two horizons. For a tone, this quantity would have to vanish at both ends. The equation shows that it can only increase along the way. Both cannot be true, so there is no such tone.

What remains is a bounded range of pitches and patterns. The paper cuts this range, together with the range of black holes, into 560,651 small boxes. In each box the computer follows the wave from the event horizon and from the cosmological horizon, and shows that the two halves cannot be joined into one wave.

The computer does not use rounded numbers as if they were exact. Every quantity is held between a lower and an upper bound, and every rounding is made outwards. The true value is therefore always inside the bounds, and an inequality checked this way is proved, provided the program, the compiler and the processor do what they should. The whole computation was run in two differently compiled versions, which gave identical output.

# What the result covers {#sec.scope .unnumbered}

The theorem is about linear waves. They move on the black hole but do not change it. In Einstein's full theory waves also bend spacetime, and that is a different and harder question.

It is also about smooth waves. If rougher initial data are allowed, blueshift wins again, as Dafermos and Shlapentokh-Rothman showed [DSR]. The answer depends on which disturbances one counts as physical.

Finally, the black holes in the family carry a charge near the largest possible one, while black holes in the sky are expected to carry very little. The theorem does not describe an observed object. It shows that in the linear theory the failure of censorship is not an accident of one finely tuned black hole, because it holds on a whole open range of charges and cosmological constants.

# Read the research paper {#sec.paper .unnumbered}

The full paper, with the proofs, is *A quasinormal-mode free strip and linear scalar strong cosmic censorship on an open family of Reissner-Nordström-de Sitter black holes*, by Michaël Perreault.

# Code and data {#sec.code .unnumbered}

The repository for the paper, its code and its data is https://github.com/mik-tf/rnds-strong-cosmic-censorship, and the archived DOI is added in version 1.0.1. In its folder `certificate/`, the command `make full` repeats the whole computation and `make fast` repeats a small sample.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Peter Hintz and András Vasy, whose analysis of linear waves near the Cauchy horizon in *Analysis of linear waves near the Cauchy horizon of cosmological black holes*, Journal of Mathematical Physics 58 [HV], led us to the extension of waves across the Cauchy horizon on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic) and Gemini (Google) were used in December 2026, under the author's direction, for drafting, figures and checks.

# References {#sec.references .unnumbered}

[CCDHJ] V. Cardoso, J. L. Costa, K. Destounis, P. Hintz, A. Jansen, *Quasinormal modes and strong cosmic censorship*, Phys. Rev. Lett. 120 (2018), 031103, [arXiv:1711.10502](https://arxiv.org/abs/1711.10502).

[Chr] D. Christodoulou, *The formation of black holes in general relativity*, EMS Monographs in Mathematics, European Mathematical Society, Zürich (2009), [arXiv:0805.3880](https://arxiv.org/abs/0805.3880).

[DSR] M. Dafermos, Y. Shlapentokh-Rothman, *Rough initial data and the strength of the blue-shift instability on cosmological black holes with $\Lambda>0$*, Class. Quantum Grav. 35 (2018), 195010, [arXiv:1805.08764](https://arxiv.org/abs/1805.08764).

[HV] P. Hintz, A. Vasy, *Analysis of linear waves near the Cauchy horizon of cosmological black holes*, J. Math. Phys. 58 (2017), 081509, [arXiv:1512.08004](https://arxiv.org/abs/1512.08004).

[N] Neko2333OWO, *A certified spectral gap and the failure of strong cosmic censorship for linear waves on an explicit Reissner-Nordström-de Sitter black hole*, Zenodo (2026), <https://doi.org/10.5281/zenodo.24285821>.

[Pen] R. Penrose, *Singularities and time-asymmetry*, in S. W. Hawking and W. Israel (eds.), *General Relativity: An Einstein Centenary Survey*, Cambridge University Press (1979), 581-638.
