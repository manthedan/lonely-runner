# Nearly cubic energy below the six-fifths height exponent

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`V`$ be a set of at most $`N`$ distinct positive integer speeds. For uniform time on the circle write

```math
p_N(V)=\Pr_t(\|vt\|>1/N\ \text{for every }v\in V),\qquad
E(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\}.
```

Here $`\|\cdot\|`$ denotes distance to the nearest integer.

**Theorem.** Fix $`0<\alpha<1/5`$ and $`\kappa>0`$. There exist $`\delta>0`$ and $`P_0`$ depending only on those parameters such that

```math
P_0\le P\le N^\alpha,\qquad V\subset [1,NP],\qquad
p_N(V)<\delta
  \quad\Longrightarrow\quad E(V)>N^3 P^{-\kappa}.
```

In particular, for each fixed $`0<\beta<1/5`$,

```math
p_N(V)\longrightarrow 0,\qquad
  \frac{\max V}{\gcd V}\le N^{6/5-\beta}
  \quad\Longrightarrow\quad E(V)=N^{3-o(1)}.
```

Indeed the common divisor can be cancelled in the equation and absorbed into the time parameter. Take $`P=N^{1/5-\beta}`$ and then use every fixed $`\kappa>0`$ and the upper bound $`E(V)\le N^3`$. The theorem also applies to arbitrarily slow divergence of $`P`$. The conclusion allows $`E(V)/N^3`$ to tend to zero. Neither the endpoint exponent nor general polynomial heights are covered. This is a necessary condition for almost coverage at the Lonely Runner radius.

The [previous result](../energy-exponent/README.md) took $`\alpha=10^{-6}`$. We use its determinant and displacement arguments. The new estimates concern the angular integral for the third moment.

* [Short paths](nonrational.md) gives a separate denominator cutoff at each physical height. In rank two the solutions attached to paths joining fixed endpoints lie on a line after normalization. Spacing on this line improves the rational approximation at the starting angle. A determinant estimate excludes rank three at the chosen path lengths.
* [Rational arcs](finite.md) smooths at a resolution depending on the real offset from the rational. A large sieve bounds the second moment across conductors. Combining a bound on the first norm with a character estimate handles the mixed square without fourth moments of periodic tests. The same character estimate handles an equality case for the cubic moment.

## 1. The moment to be proved

Take $`0<\kappa<1`$, decreasing it if necessary, and write $`\xi=1/\alpha-5>0`$. Suppose

```math
P\to\infty,\qquad N\ge P^{5+\xi},\qquad
V\subset [1,NP],\qquad E(V)\le N^3P^{-\kappa}.
```

After deleting $`o(N)`$ speeds, for **every** sublist $`V'`$ of the remaining list the expected number of ordered triples of hits with pairwise distinct centers is

```math
(2|V'|/N)^3+o(1). \tag{1}
```

A hit means $`|vt-m|\le 1/N`$ for a speed $`v\in V'`$ and an integer numerator $`m`$. Its center is $`m/v`$ modulo one. We count triples before any merging of intervals.

Use [Energy exponent, §1](../energy-exponent/README.md#1-deletion-and-pair-estimates) to delete speeds through $`N`$, those failing the divisor bound through $`P^{1000}`$ and those with reciprocal sum of prime factors above $`P^3`$ exceeding $`1/P`$. Each retained label or divisor thereof has at most $`P^{o(1)}`$ divisors through $`P^{1000}`$ and $`o(\log P)`$ distinct prime factors through that cutoff. All divisor counts on labels below are truncated within this range. In particular this proof places no upper bound on $`N`$ in terms of $`P`$.

On the retained list,

```math
\#\{(v,w):\max(v,w)/(N\gcd(v,w))\le P^{\kappa/8}\}=o(N^2). \tag{2}
```

The proof and the marked pair argument in [Energy exponent, §4](../energy-exponent/README.md#4-contradiction-for-an-almost-cover) use only the deletions, energy and $`P\to\infty`$. If $`p_N(V)\to0`$, the same is true after deletion by the union bound. Hence [the two-displacement inequality](../short-relations/moments.md#4-two-displacements) gives a lower bound of $`(2|V'|/N)^3+1/80-o(1)`$ on the full retained list $`V'`$, contradicting (1). Failure of the theorem for fixed parameters would give such a sequence by taking $`\delta\downarrow0`$ and $`P_0\to\infty`$. It remains to prove (1).

## 2. Reduction and normalizations

Use [the exact determinant identity](../speed-energy/README.md#2-an-exact-triple-identity) and the reduction in [Energy exponent, §2](../energy-exponent/README.md#2-reduction-to-the-fourier-estimates). We recall the bounds to track the size of $`N`$ that is required. Use dyadic roles $`(NB_i/2,NB_i]`$ with endpoints descending from $`NP`$ and $`P\ge B_1\ge B_2\ge B_3\ge1`$. Sum over the ordering of the roles with a fixed tie convention. For a triple gcd $`g`$ write

```math
H=B_1/g,\qquad h_i=B_i/g,\qquad
n_g=\#\{v\text{ retained}:g\mid v\},\qquad \mu=n_g/N.
```

Writing $`w_i`$ for the labels after division, the nonzero integer coefficients in the identity satisfy

```math
\sum_i A_i w_i=0,\qquad |A_i|\le 2H,\qquad |A_1|\le 2h_2.
```

There are no such triples of coefficients for $`g>2P`$. For fixed coefficients Cauchy gives at most $`\sqrt{n_g E_g}`$ choices, where $`E_g`$ is the energy after division of the multiples of $`g`$. The determinant prefactor is $`1/(N^2 H)`$. Thus the total for $`H<P^{\kappa/8}`$ per choice of roles is

```math
\ll P^{\kappa/4}N^{-2}\sum_{g\le 2P}\sqrt{n_g E_g}
  \lesssim P^{-\kappa/4},
```

by the divisor deletion, writing $`\lesssim`$ for losses $`P^{o(1)}`$. Triples in these ranges are also $`o(N^3)`$ in number by (2). The groups with $`\mu<P^{-5}`$ cost $`\lesssim P^{-3}`$ using $`n_g^2`$ per coefficient vector, and have $`o(N^3)`$ triples.
Consequently the required ranges satisfy

```math
P^{\kappa/8}\le H\le P,\qquad H/P\le h_i\le H,\qquad P^{-5}\le\mu\le1.
```

The lower bound on $`h_i`$ follows from $`B_i/B_1\ge1/P`$. Losses $`H^{o(1)}`$ and $`P^{o(1)}`$ are interchangeable. Each energy after division is at most $`N^3 H^{-\kappa}`$.

Use the [separated coprimality test](../speed-energy/README.md#3-separation-and-the-main-term) through primes $`P^{110}`$ as in the reduction cited above. It gives nonnegative weights bounded by $`P^{o(1)}`$ and excludes every such prime from at least one of the three supports. The contribution due to larger common primes is $`O(P^{5-110})`$ per choice of ranges by the same two-label bound. After [tensor approximation and dyadic splitting](../speed-energy/range.md#6-continuum-approximation-with-vanishing-coordinates), the normalized integral for each piece is

```math
NH^2\int_{\mathbb R/\mathbb Z} B_1(\theta)B_2(\theta)B_3(\theta)\,d\theta,
```

where we now use $`B_i(\theta)`$ for a sum. In one role, suppressing its index, the form is

```math
B(\theta)=\frac1{NH}\sum_{Nh/2<w\le Nh} f(w)
\sum_{m\ge1}\psi(Qm/H)e(\pm mw\theta),
  \qquad e(t)=\exp(2\pi i t).
```

Here $`1\le Q\le H`$, $`|f|\lesssim1`$ on the divided support, and the smooth tests $`\psi`$ have uniform bounds of all orders and support in a fixed compact subinterval of $`(0,\infty)`$. We can impose $`Q_1\gg H/h_2`$ before splitting the integral, since the equation forces $`|A_1|\ll h_2`$ on both the discrete and continuous planes for the fixed support.

## 3. Arcs for unequal heights

Fix $`0<\epsilon<\min(.01,\xi/20)`$ and $`0<\eta<\min(\kappa/2000,\epsilon/20)`$. The common arcs have

```math
\theta=c/q+u/(NH^2),\qquad (c,q)=1,\qquad
q\le H^3 P^\epsilon,\qquad q|u|\le H^3 P^\epsilon.
```

They are disjoint since $`2H^4P^{2\epsilon}<N`$. A role of height $`h`$ takes as major only the arcs with $`q\le H^2\max(1,h) P^\epsilon`$. On these put $`u'=hu/(QH)`$. On $`|u'|\le H^\eta`$ let $`Z`$ be the terms with $`q\mid w`$ in that role, setting $`Z=0`$ elsewhere. Write $`R=B-Z`$ globally and

```math
\mathcal I(F)=NH^2\int_{\mathbb R/\mathbb Z}F(\theta)\,d\theta.
```

On arcs this is integration in $`du`$ summed over reduced numerators and denominators. Let $`\mu_d`$ count the labels in that role divisible by $`d`$, divided by $`N`$. As in [the physical estimates](../speed-energy/range.md), counting integers, Cauchy on sums and divisor deletion give

```math
\mu_d\ll\min\{\mu,h/d,(hH^{-\kappa}/d)^{1/4}\},\qquad
  \sup_d d\mu_d^2\ll hH^{-\kappa/3},\qquad
\sum_b\mu_{bd}\lesssim \mu_d, \tag{3}
```

where all products $`bd`$ and indices $`d`$ here are through $`P^{100}`$. We have $`|Z|\lesssim\mu_q/Q`$.

We check the one-direction case in the preliminary [supremum bound for $`R`$](../speed-energy/rational.md#1-preliminary-size-estimates) on these major arcs. In its window $`\|w\theta\|\le QH^{-1+\eta/2}`$, two independent rows give a doubled window with $`O(NhQH^{-1+\eta/2})`$ lattice points as there, which suffices since $`h\le H`$. If at least $`N/H`$ labels have the same center of reduced denominator $`d`$, then $`d\ll hH`$. The distance between this center and $`c/q`$ is at most

```math
\frac{2QH^{-1+\eta/2}}{Nh}+\frac{HP^\epsilon}{Nq}.
```

Multiplying by $`dq`$ gives $`O((QqH^{\eta/2}+hH^2 P^\epsilon)/N)=o(1)`$. Thus these centers agree and $`|u'|\ll H^{\eta/2}`$, so the terms were removed in $`R`$. This verifies the same bound $`|R|\lesssim H^{-\kappa/4+\eta}`$ with the smaller $`N`$.

The [minor estimate](nonrational.md) on the complement of each role's major arcs and [rational estimate](finite.md) on that role's major arcs give, with some $`\gamma>0`$,

```math
\mathcal I(|R_i|^3)\ll\mu H^{-\gamma},\qquad
\mathcal I(|Z_i|\,|R_j|^2\,\mathbf1_{\{j\text{ major}\}})
  \ll\mu H^{-\gamma}\quad (i\ne j). \tag{4}
```

In the second estimate [the mixed square](finite.md#6-the-mixed-square) uses $`i`$ as the primed role. The integration domains for a fixed $`q`$ are independent of $`c`$. Restricting either supremum estimate or a nonnegative square integral to the given offsets is allowed. The constant projection at small offsets uses (3) as in [the mixed estimate across scales](../speed-energy/range.md#4-a-mixed-square-estimate).

There is also a direct bound when some role is minor. Globally

```math
\mathcal I(|B|^2)\lesssim\mu H,\qquad
\mathcal I(|Z|^2)\lesssim
  \frac{H^{1+\eta}}{Qh}\sum_q q\mu_q^2\lesssim \mu H^{1+\eta}.
```

The first bound counts factorizations as in [Short paths, §1](nonrational.md#1-two-amplitude-levels). The second uses the length of the offset interval for $`Z`$, then (3). On any common arc with a minor role we have $`q>H^2 P^\epsilon`$, so every central term satisfies $`|Z|\lesssim H/q\le H^{-1}P^{-\epsilon}`$. Off the common arcs all central terms vanish. Hence by Cauchy any term involving a central factor on the region with a minor role costs $`\lesssim\mu H^\eta P^{-\epsilon}`$. On the remaining region (4), Hölder and Cauchy suffice for all terms with at most one central factor. All these errors save a fixed power relative to $`\mu`$.

## 4. Two central factors and the main term

It remains to treat

```math
q=1,\qquad |u|\le H^\eta T_*,\qquad
T_*=\min_i (Q_i H/h_i) \tag{5}
```

and terms with at least two central factors outside (5) where all three roles are major. The whole interval (5) is included since $`T_*\le Q_1\le H`$. On it all three sums equal their central parts. Three central factors cannot coexist elsewhere, by the coprimality test and the definition of $`T_*`$.

For two central factors outside (5) apply [the two-central-factor calculation](../speed-energy/range.md#5-the-two-central-factors), with $`\tau=\kappa/16`$. Indeed for $`q>1`$ with both central supports nonempty every remaining label is coprime to $`q`$. Each prime dividing $`q`$ is below the cutoff for the coprimality test and divides some label in both central supports. The remaining factor is the full sum in its role, so its average over $`c`$ is $`\lesssim 1/(Qq)`$ for its parameter $`Q`$. The same bound is trivial at $`q=1`$. The domains here still take **all** unit numerators for fixed $`q,u`$. All offset bounds in that calculation are upper bounds from the two central windows, or the lower bound on the noncentral displacement at $`q=1`$. They persist under the additional arc restrictions. Thus the integrated error is $`O(\mu H^{-\gamma})`$, decreasing $`\gamma>0`$ if necessary.

Finally [the continuum calculation](../speed-energy/range.md#6-continuum-approximation-with-vanishing-coordinates) applies on (5). In particular the replacement of sums of multipliers by integrals uses Poisson summation for $`Q_i\le H^{1-\tau}`$. For a larger $`Q_i`$ the bound comes from $`T_* /(Q_1Q_2Q_3)`$, using also $`\mu_1`$ in (3) for the second role when $`h_2<H^{2\tau}`$. This handles a coordinate tending to zero. The omitted strips near the coordinate planes of the continuous coefficients are estimated there as well. The only requirements on $`\eta`$ in these steps are positivity and smallness compared to $`\tau`$ and the energy savings, both satisfied here.

For any fixed smoothing tolerance the resulting relative power savings sum to $`o(1)`$ by $`\sum_{g\le 2P}n_g/N\lesssim1`$, $`H\ge P^{\kappa/8}`$ and only logarithmically many choices in each dyadic parameter. As in [the summation argument](../speed-energy/range.md#7-summation-and-conclusion), averaging over the bits gives the continuum mass per triple equal to $`8/N^3`$ up to an arbitrarily small fixed multiple of $`1/N^3`$, with $`o(N^3)`$ triples omitted. Sending the tolerance to zero proves (1). All mass and divisor estimates on retained labels remain upper bounds on any further sublist.

## 5. Checks

Run the [finite checks](check_six.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_six.py
```

The script compares the determinant identity with direct integration over 240 partitions of the time circle, tests the rank-two spacing argument on 596 rational examples with small displacements, and checks the length choices and mixed interpolation on finite grids of exponents. These examples test finite steps. The limiting estimates require the written arguments.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
