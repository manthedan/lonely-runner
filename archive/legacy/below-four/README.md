# Nearly cubic energy below the nine-sevenths height exponent

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

If the forbidden intervals at the Lonely Runner radius cover most of the circle, how many pairs of speeds must have the same sum as another pair? The following result concerns the exponent in that count.

For a set $`V`$ of at most $`N`$ distinct positive integer speeds write

```math
E(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\},\qquad
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for every }v\in V).
```

Time is uniform on the circle, and $`\|\cdot\|`$ is distance to the nearest integer.

**Theorem.** Fix $`0<\alpha<2/7`$ and $`\kappa>0`$. There exist $`\delta>0`$ and $`P_0`$ depending on these parameters such that

```math
P_0\le P\le N^\alpha,\quad V\subset[1,NP],\quad
p_N(V)<\delta\quad\Longrightarrow\quad E(V)>N^3P^{-\kappa}.
```

In particular for each fixed $`0<\beta<2/7`$,

```math
\max V/\gcd V\le N^{9/7-\beta},\qquad p_N(V)\to0
  \quad\Longrightarrow\quad E(V)=N^{3-o(1)}.
```

Dividing out a common factor preserves both quantities. Take $`P=N^{2/7-\beta}`$, use all fixed $`\kappa>0`$, and observe that three entries determine the fourth. A constant fraction of $`N^3`$ is not obtained. The result leaves open the endpoint and arbitrary polynomial heights, as well as the Lonely Runner Conjecture.

## 1. The moment and the two overlap problems

Take $`0<\kappa<1`$ by decreasing it if necessary. Write $`\xi=1/\alpha-7/2`$, reducing $`\xi`$ to lie in $`(0,1/2)`$ if needed. Suppose

```math
P\to\infty,\qquad N\ge P^{7/2+\xi},\qquad
V\subset[1,NP],\qquad E(V)\le N^3P^{-\kappa}.
```

Then we can delete $`o(N)`$ labels so that on the remaining list or **any** further sublist $`V'`$ the expected number of ordered triples of hits at three different centers is

```math
(2|V'|/N)^3+o(1). \tag{1}
```

A hit is a pair $`(v,m)`$ with $`v\in V'`$, $`m\in\mathbb Z`$, $`|vt-m|\le1/N`$, and its center is $`m/v`$ modulo one. We count all hits before merging.

The [five-fourths proof](../sparse-paths/README.md) first associates rational approximations to large values of a trigonometric sum, then repeats the analysis after sorting the multipliers according to their interaction with the denominators. Shortening the physical range for fixed height ratio $`P`$ presents two new problems.

1. A sampled angle may now belong to several rational intervals. [The two passes](paths.md) assign fractions to both ends of paths in an incidence graph. [Counting ambiguous cells](ambiguity.md) bounds the sum of denominators weighted by offset scales after discarding a small part of the path weight. This makes the assignments consistent where they are needed.
2. Even on the selected family, samples of the same polynomial at different rational frequencies may be too close for the earlier norm estimate. [The projection estimates](finite.md) allow a loss from this overlap. The upper bound on the number of denominators, a physical integral estimate and the [Weyl bound of Petrow and Young](https://arxiv.org/pdf/1908.10346#page=1) give incompatible requirements in the case where the loss matters.

## 2. Common arcs for the central terms

Use [the determinant reduction](../energy-height/README.md#2-reduction-and-normalizations) with the deletion in §1 there. Its estimates do not require the previous lower bound on $`N`$ in terms of $`P`$. Each retained triple gcd $`g`$ gives a mass $`\mu`$ equal to the number of retained multiples of $`g`$ divided by $`N`$. After dividing the labels by $`g`$ we have three dyadic roles with physical upper endpoints $`Nh_i`$, where

```math
P^{-5}\le\mu\le1,\qquad P^{\kappa/8}\le H=h_1\le P,\qquad
H/P\le h_i\le H.
```

We integrate the product of three sums with measure $`d\nu=NH^2\,d\theta`$ on the circle. In one role the sum is

```math
B(\theta)=\frac1{NH}\sum_{Nh/2<v\le Nh} f(v)
\sum_{m\ge1}\psi(Qm/H)e(\pm mv\theta),\qquad 1\le Q\le H,
```

with $`e(t)=\exp(2\pi it)`$. The divisor bounds, energy, separated supports, weights and smooth tests are as in that reduction. In particular the energy of each role is at most $`N^3H^{-\kappa}`$.

Fix $`0<\epsilon<\min(.0001,\xi/100)`$ and $`0<\eta<\min(\kappa/2000,\epsilon/20)`$. Our **common arcs** are just

```math
\theta=a/q+u/(NH^2),\qquad (a,q)=1,\qquad
q\le H^2 P^\epsilon,\qquad q|u|\le H^3P^\epsilon. \tag{2}
```

These are disjoint by rational spacing, since $`2H^3P^{2\epsilon}<N`$ eventually. They satisfy [the projection ranges](finite.md) in every role. For one role put $`Y=Nh`$, $`M=H/Q`$, and

```math
u'=hu/(QH),\qquad U=\max(1,|u'|)=\max(1,YM\|\theta-a/q\|).
```

On (2) let $`Z`$ consist of the terms with $`q\mid v`$ when $`|u'|\le H^\eta`$, and take $`Z=0`$ otherwise, including outside (2). Set $`R=B-Z`$ everywhere. The [mixed square bound](finite.md#2-the-mixed-square) gives

```math
\int |Z_i|\,|R_j|^2\,d\nu\ll\mu H^{-\gamma}
  \quad(i\ne j) \tag{3}
```

for some fixed $`\gamma>0`$. It remains to show

```math
\int |R|^3\,d\nu\ll\mu H^{-\gamma} \tag{4}
```

in each role, reducing $`\gamma`$ if needed.

## 3. Combining the cubic estimates

Call a reduced fraction at an angle eligible in this role if

```math
qU\le hH^2 P^\epsilon/Q^3. \tag{5}
```

This implies $`q\le H^2\max(1,h)P^\epsilon`$ and $`q|u|\le H^3P^\epsilon`$. Eligibility is used to estimate (4). Central terms continue to be defined by (2).

At any fraction in the projection ranges write $`Z_{a/q}`$ for the local central sum, defined by the same divisibility and offset tests. We use two bounds from [the square calculation](../sparse-paths/finite.md#1-the-low-denominators-and-the-mixed-square).

```math
|Z_{a/q}|\lesssim h/(Qq),\qquad
\sum_{q,a}\int |Z_{a/q}|^2\,du \lesssim H^{1+\eta}\mu. \tag{6}
```

The sum uses the local offsets with multiplicity, since its proof simply sums $`q\mu_q^2`$ where $`\mu_q`$ is the role mass divisible by $`q`$. Here $`\lesssim`$ allows a factor $`P^{o(1)}`$. We consider two regions.

**An eligible fraction has $`q^2 U\le YP^{-4\epsilon}`$.** A point of this kind lying in (2) must have this eligible fraction as its common center. Indeed $`q\le\sqrt{Nh}P^{-2\epsilon}`$ and the common denominator is at most $`H^2P^\epsilon`$. Distinct centers cannot both reach the point since

```math
\frac{HP^\epsilon}{N}
  \left(\sqrt{Nh}P^{-2\epsilon}+H^2P^\epsilon\right)
  =o(1)
```

by the lower bound on $`N`$. Thus if the point is outside (2), its eligible fraction necessarily has $`q>H^2P^\epsilon`$. In this case (6) gives $`|Z_{a/q}|\lesssim H^{-1}P^{-\epsilon}`$, so the cubic integral of the local central terms in this case saves a power by the square bound. The integral of $`|B-Z_{a/q}|^3`$ saves a power throughout this first region by [the low-band bound](finite.md#1-low-bands). In using this estimate one may sum over all eligible fractions in the region, counting overlaps, and pass to dyadic bands meeting the inequality up to a factor two. Together these estimates give the desired bound on $`R`$.

**Every eligible fraction has $`q^2 U> YP^{-4\epsilon}`$.** This includes angles without eligible fractions. The [path extraction](paths.md) and [estimate on a sparse family](finite.md#3-projection-on-a-sparse-family) give the bound in (4) for $`B`$ itself here. A failure would yield a dyadic level with the retained measure, multiplier restriction and either denominator sum bound of that extraction. On the resulting band the sum over fractions of the measures above the required threshold, times the cube of the original level, would be $`\gtrsim\mu`$. This contradicts the third conclusion of the projection estimates.

We must also bound the common central term on this second region. At a common center satisfying (5), nonzero $`Z`$ implies $`U\le H^\eta`$. Thus

```math
|Z|\lesssim h/q\ll \sqrt{hH^\eta P^{4\epsilon}/N}
  \le P^{-1.2}
```

for large $`P`$. For a common center failing (5), use

```math
|Z|\lesssim H^\eta Q^2/(H^2P^\epsilon),\qquad
\int |Z|^2\,d\nu\lesssim \mu H^{1+\eta}/Q.
```

The first follows by the same offset restriction and $`qU>hH^2P^\epsilon/Q^3`$. For the second, retain $`1/Q`$ in (6), using $`|Z|\lesssim\mu_q/Q`$ and the offset duration $`2QH^{1+\eta}/h`$. The resulting cubic cost is $`\lesssim\mu H^{2\eta} P^{-\epsilon}`$ since $`Q\le H`$. This also saves a fixed power, completing (4).

For clarity, the [one-direction supremum argument](../energy-height/README.md#3-arcs-for-unequal-heights) used in the earlier projections remains available. On (2) we have $`Qq\le H^3P^\epsilon`$. The same holds on (5). On either set, $`(QqH^{\eta/2}+hH^2 P^\epsilon)/N=o(1)`$, which was the needed spacing check. The product $`Qq`$ is unchanged by replacing $`Q,q,u`$ with $`QD,q/D,Du`$ for a divisor $`D`$ of $`q`$, as in the restricted multiplier argument.

## 4. Conclusion and checks

By Hölder and Cauchy, (3) and (4) suffice for terms with at most one central factor. For the other terms apply [the calculation with two central factors and the continuum argument](../energy-height/README.md#4-two-central-factors-and-the-main-term). The upper cutoff for $`q`$ in (2) is smaller, but this region still takes all reduced numerators at each $`q,u`$. The two-factor estimate therefore applies, with unchanged restrictions from the central windows. The whole principal interval $`q=1`$, $`|u|\le H^\eta\min_i(Q_iH/h_i)`$ remains in (2), since $`h_1=H`$. The continuum approximation and summation of relative power savings are unchanged. This proves (1). By [the pair estimates and displacement argument](../energy-height/README.md#1-the-moment-to-be-proved), (1) is incompatible with $`p_N(V)\to0`$. Failure of the theorem would supply such a sequence by taking $`\delta\downarrow0`$ and $`P_0\to\infty`$.

Run both scripts with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_overlap.py
python3 -IB check_finite.py
```

[Cell checks](check_overlap.py) test counts of pairs of rational intervals on a finite mesh and the exponents in the weighted family argument. [Projection checks](check_finite.py) test the exceptional interval estimate and the final exponent comparisons. These examples check finite steps. The asymptotic conclusions require the written proofs.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
