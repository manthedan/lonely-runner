# Nearly cubic energy below the five-fourths height exponent

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

The third moment of hits at distinct rational centers gives an additive restriction on lists that almost cover the time circle. We extend the [six-fifths result](../energy-height/README.md) by counting how many rational denominators can carry a large moment at once.

Write $`V`$ for a set of at most $`N`$ distinct positive integer speeds. Let

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/N\text{ for all }v\in V),\qquad
E(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\}.
```

Here time is uniform and the norm is distance to the nearest integer.

**Theorem.** For each fixed $`0<\alpha<1/4`$ and $`\kappa>0`$ there are $`\delta>0`$ and $`P_0`$ such that

```math
P_0\le P\le N^\alpha,\quad V\subset[1,NP],\quad
p_N(V)<\delta\quad\Longrightarrow\quad E(V)>N^3P^{-\kappa}.
```

In particular for any fixed $`0<\beta<1/4`$,

```math
p_N(V)\to0,\quad \max V/\gcd V\le N^{5/4-\beta}
  \quad\Longrightarrow\quad E(V)=N^{3-o(1)}.
```

Indeed both quantities are preserved by cancelling a common divisor. Take $`P=N^{1/4-\beta}`$, let $`\kappa`$ be arbitrarily small and use $`E(V)\le N^3`$. The exponent statement allows a vanishing fraction of the cubic maximum. The argument gives no conclusion at the endpoint $`5/4`$ or for arbitrary speeds.

## 1. Moment and proof strategy

Decrease $`\kappa`$ into $`(0,1)`$ if necessary and write $`\xi=1/\alpha-4>0`$. Assume

```math
P\to\infty,\qquad N\ge P^{4+\xi},\qquad
V\subset [1,NP],\qquad E(V)\le N^3P^{-\kappa}.
```

After one deletion of $`o(N)`$ speeds, on **any** further sublist $`V'`$ the expected number of ordered triples of hits at pairwise distinct centers is

```math
(2|V'|/N)^3+o(1). \tag{1}
```

A hit is a pair $`(v,m)`$ with $`v\in V'`$, $`m`$ integral and $`|vt-m|\le 1/N`$. Its center is $`m/v`$ modulo one. All hits count before any merging at equal centers.

Here is the issue with lowering the threshold on $`N`$. Near a rational $`c/q`$, the Fourier estimates use projections indexed by divisors of $`q`$. When $`N`$ is smaller, samples of the same trigonometric polynomial coming from distinct divisors can be closer together than its resolution. Treating all denominators at once may then lose a power in the moment estimate.

* [The path argument](paths.md) uses two applications of the same counting method. The first locates angles near fractions. The second keeps multipliers with a prescribed range of gcds with the denominator. Two independent path equations give rational replacements at **both** endpoints. The equation between those rational points limits the starting denominators that can share a terminal point. This bounds a weighted sum over the denominators.
* [The projection argument](finite.md) uses that sum to count pairs of close fractions. A bound on their total contribution replaces the uniform separation of all samples. The restriction by gcd is compatible with this step because the divisor used in restricting the multiplier also reduces the denominator in the phase.

## 2. Assembly

Use [the deletion and determinant reduction](../energy-height/README.md#1-the-moment-to-be-proved) of the six-fifths proof, §§1–2. This part uses only $`P\to\infty`$ and the energy hypothesis in the stated height range. In particular, for each retained triple gcd $`g`$, let $`\mu`$ count retained multiples of $`g`$ divided by $`N`$. Order the three dyadic speed ranges by decreasing upper endpoint and divide by $`g`$. Their new upper endpoints are $`Nh_i`$ with

```math
P^{-5}\le\mu\le1,\qquad
P^{\kappa/8}\le H=h_1\le P,\qquad H/P\le h_i\le H.
```

On each piece the normalized integral uses measure $`NH^2\,d\theta`$ and three factors. A factor for one role has the form

```math
B(\theta)=\frac1{NH}\sum_{Nh/2<v\le Nh} f(v)
\sum_{m\ge1}\psi(Qm/H)e(\pm mv\theta),\qquad
1\le Q\le H,\qquad e(x)=\exp(2\pi i x).
```

Here $`v`$ is a divided speed, the support has energy at most $`N^3H^{-\kappa}`$, and the weights, smooth tests and divisor bounds are as in that reduction. In particular $`|f|\le H^{o(1)}`$, each label has only $`P^{o(1)}`$ divisors through $`P^{1000}`$, and the tests belong to bounded smooth families supported in a fixed compact subinterval of $`(0,\infty)`$.

Fix $`0<\epsilon<\min(.01,\xi/20)`$ and $`0<\eta<\min(\kappa/2000,\epsilon/20)`$. The common arcs are

```math
\theta=c/q+u/(NH^2),\qquad (c,q)=1,\qquad
q\le H^3 P^\epsilon,\qquad q|u|\le H^3 P^\epsilon.
```

They are disjoint by $`2H^4P^{2\epsilon}<N`$. A role of height $`h`$ takes as major just the arcs with $`q\le H^2\max(1,h)P^\epsilon`$. There let $`Z`$ consist of the terms with $`q\mid v`$ when $`|u'|\le H^\eta`$, where $`u'=hu/(QH)`$. Use $`Z=0`$ elsewhere, and write $`R=B-Z`$. The one-direction check in [the earlier arc argument](../energy-height/README.md#3-arcs-for-unequal-heights) still applies since

```math
(QqH^{\eta/2}+hH^2P^\epsilon)/N=o(1).
```

The same estimate holds for the role parameters after division of both the phase denominator and the multipliers by a common $`D`$, as $`Q`$ is then replaced by $`QD`$, $`q`$ by $`q/D`$ and $`u`$ by $`Du`$.

We obtain, for some $`\gamma>0`$,

```math
\begin{aligned}
  NH^2\int |R_i|^3\,d\theta &\ll\mu H^{-\gamma},\\
  NH^2\int |Z_i|\,|R_j|^2\,d\theta &\ll\mu H^{-\gamma}\qquad(i\ne j).
\end{aligned} \tag{2}
```

For the cubic on minor arcs use [the path estimate](paths.md). For the major arcs through $`q\le P^{2+\epsilon}`$ use [the low-denominator estimate](finite.md#1-the-low-denominators-and-the-mixed-square). For larger denominators the path estimate bounds the full cubic of $`B`$. Subtracting $`Z`$ is harmless there since

```math
|Z|\lesssim P/q,\qquad
NH^2\int |Z|^2\,d\theta\lesssim H^{1+\eta}\mu
```

by the same low-denominator chapter, with $`\lesssim`$ allowing $`P^{o(1)}`$ losses.
For the mixed bound use [the mixed square estimate](finite.md#1-the-low-denominators-and-the-mixed-square) when $`j`$ is major. If $`j`$ is minor but $`Z_i`$ is active then $`q>H^2P^\epsilon`$, so $`|Z_i|\lesssim H^{-1}P^{-\epsilon}`$. Use the global square bounds there to conclude (2).

By Hölder and Cauchy this gives the required relative power saving for terms with at most one central factor. For a term with two or more central factors and any minor role, the same small supremum for a central factor and the two global square bounds suffice. For the remaining terms use [the two central factors and the main term](../energy-height/README.md#4-two-central-factors-and-the-main-term). All arc definitions, including their dependence on the role and independence of the reduced numerator, are unchanged. The principal interval on the arc at zero still lies entirely within the common arc. The continuum calculation and the summation of the relative savings use only the stated parameter and divisor bounds. This proves (1). The [pair estimates and two-displacement contradiction](../energy-height/README.md#1-the-moment-to-be-proved) now give the theorem.

## 3. Finite checks

Run both scripts with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_paths.py
python3 -IB check_sparse.py
```

[Path checks](check_paths.py) test the length choices, perturbed rational endpoints, and the constraints on their denominators. [Projection checks](check_sparse.py) test close pairs of reduced fractions, the projection onto exact conductors, the gcd restrictions and lifts of residue classes. These checks illustrate finite steps. The limiting results require the written proofs.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
