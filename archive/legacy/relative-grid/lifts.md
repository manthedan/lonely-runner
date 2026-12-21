# Rational grids with a large common multiplier

[Main results and proof index](README.md)

Use boundedly many lists of $`O(N)`$ distinct positive integer speeds in each list. A hit at v uses $`N(vt-n)\in I_v\subseteq[-C,C]`$ for an integer n, fixed C and t uniform modulo one. Marks $`f_v(n)\in[0,1]`$ depend only on $`(v,n)`$, the gcd. A mark is decreasing when its value is nonincreasing as the gcd increases in divisibility order. Winners and the decision to be among the first k labels at a center in speed order are decreasing, since divisibility enlargement can only add smaller competitors.

A score on three ordered hits is in $`[0,1]`$, requires three distinct centers and is bounded by the product of the marks. For two labels at any pair of positions impose a fixed cap on the sum of scores over the remaining labels, pointwise. Two roles are winners in sublists of W under a common election. Thus the total score is uniformly integrable by the pair cap and [the uniform square theorem](../cluster-pairs/README.md#1-the-theorems). For size $`O(N)`$ split into finitely many lists of size at most N, keeping that election. We may discard events of probability $`o(1)`$ in upper bounds. Pairwise exclusions of $`o(N^2)`$ label pairs cost $`o(1)`$ by the cap and the $`O_C(N^{-2})`$ distinct-center probability for a single pair.

## 1. Normalization

Let $`H\to\infty`$, $`H\le N^{O(1)}`$, and

```math
L=\log H,\qquad \ell=\log L,\qquad D(H)=\exp(\ell^2).
```

Suppose for an integer G of unrestricted size the union of our lists satisfies

```math
d_v=\frac G{(G,v)}\le \exp(\ell^{10}),\qquad
v/G\le NH^{O(1)}. \tag{1}
```

Any fixed power of $`\ell`$ works with corresponding changes of constants. Put $`a_v=v d_v/G`$, so $`(a_v,d_v)=1`$.

Make a common change to $`G_0\mid G`$ with $`G/G_0=H^{o(1)}`$. Use

```math
z=L^{1-1/\sqrt{\ell}},\qquad
k_p=\lceil 2\log L/\log p\rceil.
```

For each $`p\mid G`$ let $`s_p=\max_v\nu_p(d_v)`$. At $`p\le z`$ remove $`s_p+k_p`$ powers from G or all available powers if fewer. For $`p>z`$ dividing $`d_v`$ on at least $`N/\sqrt L`$ labels remove $`s_p`$ powers. There are $`O(\sqrt L\,\ell^{10})`$ primes of the latter kind by counting incidences. The total logarithmic loss is

```math
O(z(\ell^{10}+\ell)+\sqrt L\,\ell^{20})=o(L).
```

Use $`G_0`$ in (1) from now on and recompute $`a_v,d_v`$. Each new denominator divides the old one.

* All $`d_v`$ have only primes above z. The number of ordered pairs with $`(d_v,d_w)>1`$ is $`o(N^2)`$ since each denominator has $`O(\ell^{10})`$ prime factors and each remaining prime has fewer than $`N/\sqrt L`$ incidences.
* At every $`p\le z`$ still dividing $`G_0`$, $`p^{k_p}\mid a_v`$ for all v. Discard the event that any hit uses a numerator divisible by such a $`p^{k_p}`$. Its probability is $`O_C(z/L^2)=o(1)`$ by the raw numerator fractions.
* For any nonzero integer $`\Delta`$ with $`|\Delta|\le H^{O(1)}`$,

```math
\sum_{p>z,\ p\mid\Delta}\frac1p=o(1) \tag{2}
```

uniformly. Between z and L use the prime reciprocal sum and beyond L use the bound $`O(L/\log L)`$ on the number of prime factors.

## 2. The local product estimate

Use $`x=G_0 t\bmod1`$, $`t=(x+j)/G_0`$ with $`0\le x<1`$, j uniform modulo $`G_0`$. At v write $`m=d_v n-a_v j`$. The normalized hit and its lift use

```math
\frac{N}{d_v}(a_v x-m)\in I_v,\qquad
a_v j\equiv-m\pmod{d_v}. \tag{3}
```

There is at most one m before the congruence, since $`d_v=N^{o(1)}`$. The projected single weight there is

```math
\frac{1}{d_v}\,\bar f_v(m),\qquad
\bar f_v(m)=\mathbb E[f_v((m+a_vj)/d_v)\mid a_vj\equiv-m\bmod d_v].
\tag{4}
```

It is decreasing in $`(a_v,m)`$ if the original mark is decreasing. Indeed the averaged numerator traverses one class modulo $`a_v`$, with gcd with $`a_v`$ equal to $`(m,a_v)`$. At a prime p the valuation below $`\nu_p(a_v)`$ is fixed, and upon reaching that threshold further powers have their ordinary Haar divisibility probabilities capped at $`\nu_p(v)`$. The prime coordinates are independent. The mean of $`\bar f_v`$ over $`m\bmod a_v`$ is the original mean over $`n\bmod v`$.

On a triple with pairwise coprime $`d_i`$, the phase congruences in (3) are independent. Assume the three projected centers $`m_i/a_i`$ are distinct. This is the exact condition on original centers since $`m_i/a_i=G_0 n_i/v_i-j`$ on a common real lift. The window lengths tend to zero, so equality modulo one in either comparison gives equality on that lift. The average of the score off the discarded event over j is at most

```math
(1+o(1))\prod_{i=1}^3\frac{\bar f_i(m_i)}{d_i}, \tag{5}
```

uniformly for decreasing marks.

Indeed fix all prime coordinates except p after imposing the phase congruences. Compare a common p-coordinate to independent p-coordinates under each single congruence. At a position the local gcd is constant in that coordinate unless the numerator is divisible by the p-part of $`a_i`$. In the latter case, under its own congruence, the first additional divisibility requires one residue modulo p in the remaining digit, unless there is no further exponent to test. At $`p\le z`$ still dividing $`G_0`$ this case was excluded. The exclusion of numerators divisible by $`p^{k_p}`$ is a fixed decision in the lift there.

At $`p>z`$ dividing one denominator, its label has the correct conditional distribution. The other two decreasing marks are bounded by their maxima, each at most $`(1-1/p)^{-1}`$ times its independent mean since it attains its maximum off at most one class modulo p. The upper bound thus loses a factor at most $`(1-1/p)^{-2}`$.

At $`p>z`$ dividing no denominator, the first exceptional residue classes, when present, are distinct unless

```math
p\mid \Delta_{ij}=a_i m_j-a_j m_i
```

for some pair. Indeed divide the two affine forms in j by the p-parts of their respective $`a_i`$ and compare classes. Each determinant is nonzero and $`|\Delta_{ij}|\ll_C(a_i d_j+a_j d_i)/N\le H^{O(1)}`$. For a prime dividing one of them use the factor $`(1-1/p)^{-3}`$ by the maximum bound. At every other prime the decreases from the maxima occur on disjoint events. The common-lift expectation is then at most the product expectation. Divide each positive maximum out and write the marks as one minus variables in $`[0,1]`$. The common expectation is one minus the sum of the three mean decreases, bounded by the product of one minus each of them. A zero maximum gives zero.

Apply the inequalities successively by CRT, with all other coordinates fixed at each step. Averaging any coordinates preserves monotonicity at the others. The accumulated loss is $`1+o(1)`$ by (2) on the three denominators and three determinants. This proves (5).

## 3. The pair calculation on the projection

Use roles V and U satisfying (1) after §1. Suppose

```math
\#\{(v,u): H(v,u)\le JN\}=o_J(N^2)
  \quad\text{for each fixed }J>0, \tag{6}
```

where $`H(v,u)=\max(v,u)/(v,u)`$. Use arbitrary gcd marks and the projected weights (4). The expected sum on $`x\bmod1`$ over pairs with coprime denominators and distinct projected centers is

```math
\mu_V\mu_U+o(1), \tag{7}
```

where $`\mu`$ is the original single mean, including the intervals.

Put $`a=a_v,\ b=a_u,\ d=d_v,\ e=d_u,\ g=(a,b)`$ and $`A=a/g,\ B=b/g`$. The coprimality gives the reduced ratio $`v/u=Ae/(Bd)`$. With $`D'=A m_u-Bm_v`$ the mark average at fixed $`D'`$ is over g lifts. The overlap integral, after including $`1/(de)`$ and summing these lifts, is $`N^{-2}`$ times a kernel on $`D'`$ with integral $`|I_v||I_u|`$, support $`O_C(R)`$ about zero and sup norm plus total variation $`O_C(1/R)`$, for

```math
R=\frac{\max(Ae,Bd)}N=\frac{H(v,u)}N.
```

Indeed the kernel is

```math
\frac{N}{Bd}\int_{I_u}
\mathbf1_{I_v}\left(\frac{ND'+Ae y}{Bd}\right)dy
```

by unfolding the integral at $`y=N(bx-m_u)/e`$. Apply the convolution bound as in [the torus calculation](axis-window.md#2-the-one-dimensional-formula). The total nonzero contribution is $`O_C(N^{-2})`$ per pair, also when R is small.

Apply [the marked pair calculation](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) at this R. Its small-prime prefix estimate uses $`A,B`$ and the gcd marks at $`a,b`$. The proof on determinant prefixes of length $`O_C(R)`$ works unchanged. For the exceptional large primes of $`AB`$ use its weighted estimate on the original lists, since $`AB`$ divides $`T(v,u)=ABde`$. Thus the same summable tail and (6) give (7) by partial summation on both sides of zero. The omitted pairs with noncoprime denominators have negligible main term by §1.

For (6) it suffices to have the bound on the square of either list. Indeed the dyadic and dense cases of [the gcd graph estimate](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure) force a positive fraction of that list with pairwise height $`O(N)`$ if (6) fails, as explained in [the torus calculation](axis-window.md#4-the-determinant-averages).

## 4. A large denominator in a scored triple

Assume two roles are winners on sublists of W with (6) on $`W^2`$, and the third role is another such winner or raw. Use (1) and the pair caps above. On a product of sublists suppose some fixed role has

```math
d_v\ge D(H)^\epsilon \tag{8}
```

at every label after normalization for a fixed $`\epsilon>0`$. Then the expected score is at most the product of the three single means plus $`o(1)`$.

If the third role is raw, restrict first to labels among the first k at each center in its list, using speed order before imposing the interval. This is a decreasing mask of cap k at each center. Any omitted hit implies at least k raw hits in the enclosing centered window, since every preceding speed is smaller. The probability is $`O_C(1/k)`$ by the raw first moment. The total score there is uniformly negligible as k tends to infinity by the two winning roles and their pair cap. Below use fixed k and the resulting three counts.

Discard tuples with a noncoprime denominator pair and the event of §1. Denote the projected counts from (3)–(4) by $`Y_i(x)`$. On $`\max_i Y_i>B`$ omit the original score at a cost tending to zero as $`B\to\infty`$ uniformly, since this event has probability $`O_C(1/B)`$. On the rest apply (5). Say role 1 satisfies (8). Then

```math
Y_1=\mu_1+o_{L^2}(1)
```

by [Projection cuts, window](../projection-cuts/window.md), since the maximum speed is at most $`N G_0 H^{O(1)}`$, the log of the least denominator in this role is at least $`\epsilon\ell^2`$ and the numerator of the window parameter is $`O(\ell)`$. Rescale the fixed center cap to one if necessary. In the integral bound from (5) drop the pair restrictions involving role 1 and replace $`Y_1`$ by its mean at cost $`o_B(1)`$. For the other two positions retain distinct projected centers and coprime denominators. Apply (7) since one of them is in W. This proves the claim after sending B and k to infinity, using the original raw mean as upper bound throughout.

## 5. Election losses between denominator ranges

Let two sublists of W in (1) have denominators separated in size by a factor at least $`D(H)^\epsilon`$ for a fixed $`\epsilon>0`$. Their coincident-center cost is $`o(1)`$ using the full centered intervals and the internal election in each list separately. Here we sum over common centers the shorter of the two winning intervals. In particular re-election separately changes the sum of the winning fractions divided by N by $`o(1)`$.

For each v put $`h_v=(a_v,n_v)`$ at a hit. Outside a set of centers of total length $`o(1)`$ we have $`h_v\le D(H)^{\epsilon/4}`$. Indeed for $`p\le H^{C_0}`$ with a sufficiently large fixed $`C_0`$, all but $`o(N)`$ labels have $`O(\log H)`$ distinct such prime factors of $`a_v`$. This follows from the mean bound $`(\log H)^{O(1)}`$ on $`2^{\omega_{\le H^{C_0}}(a)}`$ on the initial interval of length $`NH^{O(1)}`$, by expansion and the prime reciprocal sum. Each a has at most $`\exp(\ell^{10})`$ possible d. On the remaining labels

```math
\frac1N\sum_v\mathbb E_{n_v\bmod v}\log h_v
  \le\frac1N\sum_v\sum_{p\mid a_v}\frac{\log p}{p-1}=O(\ell).
```

The sum over any $`O(\log H)`$ primes is $`O(\ell)`$ by the bound for primes through $`O(\log H)`$ and the decreasing order of $`\log p/(p-1)`$. For $`p>H^{C_0}`$ sum over the same initial interval and all d, using $`\sum_{n>H^{C_0}}(\log n)n^{-2}\ll H^{-C_0}\log H`$. This proves the claim by Markov.

At a common center of $`v=G_0 a/d`$ and $`w=G_0 b/e`$, the factor $`a/(a,b)`$ divides its numerator at v. In fact $`(ae,bd)=(a,b)(d,e)`$ since $`(a,d)=(b,e)=1`$. The corresponding statement holds for w. For the two good numerators the larger relative denominator therefore gives a smaller speed by a factor at least $`D(H)^{3\epsilon/4}`$. Charge the cost at these centers to the longer interval times this vanishing ratio. The two families of winning lengths have bounded sum.

## 6. Fixed denominators in an arithmetic comparison

In a product with three specified denominators $`d_i`$, write $`F=[d_1,d_2,d_3]`$ and $`Q=G_0/F`$. One may replace the speeds by

```math
v_i/Q=a_i F/d_i\le NH^{O(1)}
```

and use the projected marks of (4) at Q, now with all new denominators one. More precisely, condition on $`Qt\bmod1`$ and project the score off the single discarded event of §1. The resulting score has the same pair caps in this product and is at most $`1+o(1)`$ times the product of the three new decreasing marks. Each new mark has precisely the same single mean as the old one. This is §2 with Q in place of $`G_0`$. The small-prime safeguard is unchanged since F involves only primes above z. No exceptional pairs need to be removed in this assertion.

A central relation among the three speeds and hit numerators is unchanged since a common division preserves the speed equation, and the numerator vector changes by an integral multiple of the divided speed vector. The determinant cuts in any particular product are read on the divided speeds. Thus central scores which require bounds averaged over the whole family can still be handled on the original labels. There are only $`H^{o(1)}`$ denominator products, so a power saving in H permits summing arithmetic comparison errors. The factor $`1+o(1)`$ in the upper bound can be used **once** on the whole nonnegative sum. Products of single means add on disjoint label products.
