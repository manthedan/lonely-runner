# A bounded set of speeds controls many others

**AI-assisted preprint for independent review, 17 December 2026.** If the bad intervals in the Lonely Runner problem almost cover a period, a positive fraction of the speeds are rational combinations of a bounded number of speeds from the list. All coefficient heights are polynomial in the number of runners, however large the speeds. The denominator can vary with the speed.

[Class and slope estimates](slopes.md) · [Finding a set with small additive growth](dilate.md) · [Path counting, separation and growth](paths.md)

## A consequence for runners

Let $`V`$ consist of at most $`N`$ distinct positive integers. Write

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
\big(\|vt\|>1/N\text{ for every }v\in V\big)
```

for uniform time, with $`\|\cdot\|`$ denoting distance to the nearest integer.

**Corollary.** There are absolute constants $`c>0`$, $`B,R,N_0`$ with the following property. If $`N\ge N_0`$ and $`p_N(V)<c`$, delete any set of at most $`cN`$ speeds. Among the remaining speeds one can choose $`r\le R`$ speeds $`g_1,\ldots,g_r`$ such that at least $`cN`$ of the remaining speeds $`v`$ satisfy

```math
d_v v=\sum_{i=1}^r b_{v,i}g_i,\qquad
d_v,b_{v,i}\in\mathbb Z,\quad 1\le d_v\le N^B,\quad |b_{v,i}|\le N^B.
```

*Proof from Theorem 1 below.* Write $`\delta_*`$ for the constant in [Short relations on three speeds, Theorem 1](../short-relations/). Take $`c\le\min(\delta_*/4,1/12)`$. After deletion the probability is at most $`3c<\delta_*`$ by the union bound. The number $`n`$ of remaining speeds is at least $`(1-3c)N/2`$. That theorem supplies ordered triples with one relation per triple, total weight at least $`\delta_* N^2\ge\delta_* n^2`$, and both pair conditions below. Theorem 1 gives the claim on reducing $`c`$ further. $`\square`$

The starting result allows a different supporting pair for each equation. Here **one set of anchors works for all the represented speeds**. In particular this is a restriction on hypothetical counterexamples with $`N-1`$ moving speeds. It gives neither simultaneous clearance $`1/N`$ nor a polynomial bound on a common denominator. The constants for the application are ineffective.

## 1. An inverse theorem for weighted relations

For a nonzero rational $`t`$ write $`H(t)=\max(|p|,q)`$ if $`t=p/q`$ in lowest terms with $`q>0`$. A relation on three distinct speeds $`v_1,v_2,v_3`$ has the form

```math
a_1v_1+a_2v_2+a_3v_3=0,
  \qquad a_i\in\mathbb Z\setminus\{0\},
  \qquad h=\max_i |a_i|.
```

Use ordered triples, with one distinguished position, say the first. Relations are primitive ($`\gcd(a_1,a_2,a_3)=1`$), identified up to overall sign on a fixed ordered triple. Give each chosen label a positive weight $`w\le1/h`$, counting any copies together. The two required bounds are

```math
\sum_{v_3,\ \mathrm{labels}}w(v_1,v_2,v_3)\le1
  \quad\text{and}\quad
\sum_{v_2,\ \mathrm{labels}}w(v_1,v_2,v_3)\le1
```

for each choice of the two fixed speeds in the indicated positions. We call these two pairs of positions capped. No restriction on the sum with $`v_2,v_3`$ fixed is needed.

**Theorem 1.** Fix $`A_0\ge3`$. There are constants $`C_*,B>0`$ depending only on $`A_0`$ with the following property. Let $`V`$ be a set of $`n\ge1`$ distinct positive integers with a family as above, $`h\le n^{A_0}`$ and total weight at least $`\delta_0 n^2`$, where $`\delta_0>0`$. Put $`\delta=\delta_0/6`$. For some $`r\le \delta^{-C_*}`$ and some speeds $`g_1,\ldots,g_r\in V`$, at least $`\delta^{C_*}n`$ speeds have representations

```math
v=\frac{b_1g_1+\cdots+b_rg_r}{d},\qquad
|b_i|\le n^B,\quad 1\le d\le n^B,\qquad b_i,d\in\mathbb Z. \tag{1}
```

For just one label per ordered triple, the same holds with $`A_0=3`$ **without** any initial height restriction.

The weight hypotheses imply $`n\ge3`$ and $`\delta\le1/6`$. If $`\delta<1/n`$ use one speed, with $`C_*\ge1`$. Hence suppose $`\delta\ge1/n`$. In the one-label version discard heights above $`n^3`$, losing at most one unit of weight out of at least $`6n`$. In both versions there are now at most $`n^{3A_0+6}`$ labels including the choices of speeds. Discard weights below $`n^{-M_0}`$ with $`M_0=3A_0+9`$. The remaining ordered family has total weight at least $`\delta_0 n^2/2`$. Throughout the proof, constants can depend on $`A_0`$ only.

The proof has three parts.

* Group speeds with a common rational center. The variables on the centers satisfy new three-term relations. A weighted counting estimate bounds the cost of the new coefficients in terms of the number of distinct slopes used over each pair of centers. This part handles large families of rational multiples of a speed.
* Many slopes give a set with small additive growth and a large rational dilate with small additive growth. A sequence of transitions through fixed pivots gives many coefficient vectors in that set. Decoding their sums in a large base produces a polynomial-height dependence on the pivots.
* The resulting set can have density a negative power of the number of slopes. A bounded number of further pivots raises it to positive density.

The proof of Theorem 1 is self-contained. The first part is [§§2–5](slopes.md). The second uses [§§6–7](dilate.md), including a graph version of the Balog–Szemerédi–Gowers argument, and [§8](paths.md). The final growth step is in [§9](paths.md). The two pair bounds play different roles in the path count. A weaker estimate for the remaining pair is needed only within one range of scales.
