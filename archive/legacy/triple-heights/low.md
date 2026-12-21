# The contribution of triples of small normalized height

[Main results and proof index](README.md)

We use the Fourier estimates proved in [An absolute height exponent](../energy-exponent/README.md) and [Additive energy and speed height](../speed-energy/README.md). Here we sum those estimates at the exact gcd of each triple. Both the number and the size of the possible gcds may be large. The tolerance in the kernel approximation must be paid only once in this summation.

Suppose $`|V|\le N`$, $`V\subset[1,N^C]`$ for a fixed $`C`$ and $`E(V)\le N^{3-\kappa}`$ with fixed $`0<\kappa<1`$. Take

```math
P=N^{10^{-6}},\qquad
D(x,y,z)=\frac{\max(x,y,z)}{\gcd(x,y,z)}.
```

Let $`\mathcal B`$ consist of the ordered triples of distinct speeds satisfying

```math
D(x,y,z)\le NP,\qquad
\min(x,y,z)>N\gcd(x,y,z).
```

For a triple let $`J(x,y,z)`$ be the probability of three raw hits at radius $`1/N`$ with three distinct centers. We use a uniform time modulo one and centers $`j/v\bmod1`$ for label $`v`$. No assignment of winners is imposed.

**Lemma 1.** Uniformly for any set $`\mathcal G`$ of positive integers,

```math
\sum_{\substack{(x,y,z)\in\mathcal B\\ \gcd(x,y,z)\in\mathcal G}}
J(x,y,z)
  =
  \frac{8}{N^3}\#\{(x,y,z)\in\mathcal B:\gcd(x,y,z)\in\mathcal G\}
  +o(1).
\tag{1}
```

The assertion also holds with both sides restricted to any union of products of parts from a partition of the **original** speeds into $`P^{o(1)}`$ classes. This allows the earlier deletion in [A single faster speed](fast.md). In particular the error here is for the whole union.

The remaining triples of height at most $`NP`$ pass through $`O(N^{2-\kappa/8+o(1)})`$ exceptional ordered pairs. In fact if one label $`v\le Ng`$ and $`g`$ is the triple gcd, for each other label $`w`$ there are at most $`N^{o(1)}`$ choices of $`g\mid w`$. For each such $`g`$ the set $`\{v/g:v\in V,\ g\mid v,\ v/g\le N\}`$ has fourth power of its size at most $`2N E(V)`$ by Cauchy on sums. The same argument with cutoff $`N^{1+\kappa/2}`$ gives the stated pair bound even for this larger cutoff. Thus these triples cost $`o(1)`$ for the score in [Zero levels](central.md), which has total expected load at most $`N^{-2+o(1)}`$ at each pair. We make no such claim for their uncapped raw moment.

## Proof

For each $`g\in\mathcal G`$ form

```math
V_g=\{v/g:v\in V,\ g\mid v,\ N<v/g\le NP\},\qquad n_g=|V_g|.
```

Uniform time multiplied by $`g`$ is uniform. The hit centers of a given triple agree before multiplication precisely when their chosen centers agree afterwards, at a simultaneous hit. Indeed use real lifts of the time and its nearest numerators, so that in the new coordinate the differences of the three centers are $`o(1)`$. Congruence of the new centers implies equality of these lifts, hence equality also before multiplication. Thus we may work directly with the divided speeds, requiring **exactly** gcd one. The divisor bound at polynomial height gives

```math
\sum_g n_g\le NP^{o(1)},\qquad
\sum_g E(V_g)\le P^{o(1)}E(V).
\tag{2}
```

For the second estimate each nonempty quadruple of speeds can be charged only to divisors of its first label. Each divided speed has $`P^{o(1)}`$ divisors and $`o(\log P)`$ distinct prime factors, uniformly. These estimates use the fixed power $`P=N^{10^{-6}}`$.

For the variant with classes, consider each allowed ordered product separately, intersecting each role with its indicated class on lifting back by $`g`$. Use $`n_g`$ and $`E(V_g)`$ of the full divided list as upper bounds throughout. Group each of three roles in $`V_g`$ in dyadic intervals $`(Nh_i/2,Nh_i]`$ descending from $`NP`$, cutting the last one at $`N`$. Reorder the roles for estimation so that $`P\ge h_1=H\ge h_2\ge h_3\ge1`$. Write $`\mu=n_g/N`$. By [the determinant identity](../speed-energy/README.md#2-an-exact-triple-identity) and [ordering the speeds](../speed-energy/range.md#2-ordering-the-speeds), for divided speeds $`w_i`$ of gcd one the expression for $`J`$ has prefactor $`1/(N^2H)`$, a uniformly bounded kernel, nonzero coefficients $`|A_i|\le2H`$ and the constraint

```math
A_1w_1+A_2w_2+A_3w_3=0.
```

Repeats have zero contribution, by distinctness of centers.

For $`H<P^{\kappa/8}`$ the number of solutions per coefficient tuple is at most $`\sqrt{n_g E(V_g)}`$, by Cauchy on the target and then on the two difference counts. Summing first in $`g`$, the discrete cost per choice of intervals is

```math
\ll \frac{P^{\kappa/4}}{N^2}\sum_g\sqrt{n_g E(V_g)}=o(1)
```

with a power saving by (2). The corresponding triple count is $`o(N^3)`$ with a power saving too. For fixed $`g`$ there are at most $`(2NP^{\kappa/8} E(V))^{1/4}`$ labels in the smaller range, so use this for two labels and sum $`n_g`$ for the third. Also omit groups with $`n_g<NP^{-5}`$. The trivial bound $`n_g^2`$ per coefficient tuple costs at most

```math
\ll\frac{P^2}{N^2}\sum_{g:n_g<NP^{-5}} n_g^2\le P^{-3+o(1)}.
```

Their fraction of all triples is negligible by the same sum.

For the remaining groups we state precisely how we use the earlier analytic bounds. The input to [An absolute height exponent §§2–3](../energy-exponent/README.md#2-reduction-to-the-fourier-estimates) in each group is the divided list with the internal divisor parameter there set to one. Its roles need only

```math
N=P^{10^6},\quad P^{\kappa/8}\le H\le P,\quad
P^{-1}\le h_i\le H,\quad
\mu\ge P^{-5},\quad E(V_g)\le N^3 H^{-\kappa}.
```

The physical sum bounds there use counting integers, the energy of this list and the individual divisor bounds just recorded. Enforce gcd one by the [nonnegative separated bit test](../speed-energy/README.md#3-separation-and-the-main-term) using **all** primes dividing the divided speeds. This enforces the coprimality hypothesis on the supports through $`P^{110}`$ and beyond, so no error from larger primes is needed. The weights remain at most $`P^{o(1)}`$. At each prime choose the three bits uniformly subject to even parity and independently of the other primes. For a divided speed multiply twice the role bit over its prime divisors. The product of the three weights has expectation one for gcd one and zero otherwise.

Use the fixed upper and lower tensor tests from [the continuum calculation §6](../speed-energy/range.md#6-continuum-approximation-with-vanishing-coordinates), with approximation parameter $`\epsilon>0`$. For each fixed tensor, bit choice, group and ordered triple of intervals, the discrete expression summed over the three lists differs from its weighted plane integral by $`O_\epsilon(\mu H^{-\gamma})`$ for a fixed $`\gamma>0`$, by the estimates just cited. Those estimates apply before averaging the bits, with arbitrary such separated weights, and the error is relative to $`\mu`$. Uniformity in the external index $`g`$ follows since only the divided list enters. A violating sequence would itself give a sequence of divided lists satisfying all the analytic bounds' hypotheses.

By (2), summing this error over all $`g`$ and the logarithmically many dyadic scales and the $`P^{o(1)}`$ allowed products costs $`o_\epsilon(1)`$. The plane integral for the upper and lower tests has value $`(8+O(\epsilon))/N^3`$ times the bit weight product per triple, uniformly. Average over the bits. Each ordered triple now contributes to the approximation error only at its exact gcd and its unique product of classes, so that this error totals $`O(\epsilon)`$. Repeats cost $`O(1/N)`$ in the continuum expression for the same reason. Let $`\epsilon`$ decrease to zero last. This proves (1).
