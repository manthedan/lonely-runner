# The remaining range with a cap on sparse hits

[Results and proof index](README.md)

This chapter completes the capped pair theorem. We use the cap first to control the number of partners of a hit and then to estimate what happens under a family of time shifts. The argument allows every positive integer grid step $`Q=Q_N`$.

## Statement

Use the [sparse list and windows](README.md) with $`W\subset[cQN,CQN]`$. Fix an integer $`B\ge2`$. Count hits in $`W`$ using one of the following two conventions.

* For the raw count keep every hit.
* For the winner count take a fixed containing list $`V\supseteq W`$ at each $`N`$. Keep $`v`$ at $`m/v`$ precisely when it is the least label of $`V`$ at that center, as in [the progression paper](../progressions/README.md). Thus

```math
r_v(m)=\mathbf1\left\{\frac{v}{\gcd(m,v)}\nmid w
\text{ for every }w\in V\text{ with }w<v\right\}.
```

Count ordered pairs of the retained hits at distinct centers for which some grid row $`Qj`$, $`1\le j\le CN`$, hits at a third distinct center. All three hit conditions have absolute error at most $`K\delta/N`$. Each sparse pair contributes at most once. Set the result to zero if the total sparse count in this common window exceeds $`B`$, using the chosen convention. The common window determining the cap must contain both pair windows if either is made smaller. We may thin the counted pairs with the same cap and the same winner assignment. Denote the count by $`Z_\delta`$. We prove

```math
\lim_{\delta\downarrow0}\limsup_{N\to\infty}
\delta^{-2}\mathbb E Z_\delta=0. \tag{1}
```

By [the three outer ranges (1)–(2)](outer.md) with $`\gamma=1`$, it suffices to consider pairs with

```math
T>N^{1/2000},\qquad q<N^2,\qquad e<T^8,
\tag{2}
```

where $`T=Q/(v,u)`$, $`e/q=(v,u)/Q`$ in lowest terms. In particular $`q=eT`$, $`e<N^2`$ and $`T<N^2`$. All estimates below take $`N\to\infty`$ at fixed $`\delta`$ first.

## 1. Two marginals

Use the pair parameters $`D,t`$ of [Pair geometry §1](outer.md). Normalize all costs by $`\delta^{-2}`$. The sparse pair and positive determinant marginal is dominated by a fixed constant times

```math
\frac1{N^2}\sum_{v,u}\frac1{\delta T}
\sum_{1\le D\le H\delta T}\mathbb E_{t\bmod e},
\tag{3}
```

and similarly for negative determinants by symmetry. This is domination by a uniform average, which need not be the distribution after imposing the cap. Take $`\xi\delta T\le D\le H\delta T`$ with loss $`O(\xi)`$.

To take a marginal with the grid row, choose any one witnessing row for each pair at each time, for example the least. At fixed $`v,j`$ the chosen row must hit at a center different from that of $`v`$. The [distinct-center overlap estimate](README.md#removing-the-cap-for-probabilities) bounds this probability by $`(2K\delta/N)^2`$. The cutoff allows at most $`B`$ choices of the other sparse label. Thus the normalized $`(v,j)`$ marginal is bounded by

```math
O_{K,B}(1)N^{-2}\sum_{v\in W,\,1\le j\le CN}. \tag{4}
```

These are separate upper bounds. We will use (3) for exceptional sets of $`(v,u,D,t)`$ and (4) for exceptional sets of $`(v,j)`$ without assuming that $`D`$ and $`j`$ are independent.

## 2. Excluding many common primes

Set $`P=\delta^{-5}`$. Up to negligible cost in (1) we may require

```math
\sum_{p>P,\ p\mid e}1/p<1,\qquad
\sigma_{-1}(e)\ll\log(2P). \tag{5}
```

The second follows from the first since $`\sigma_{-1}(e)\le\prod_{p\mid e}(1-1/p)^{-1}`$. The product up to $`P`$ is $`O(\log(2P))`$ by [the prime estimates](entropy.md), and the remaining product is bounded by $`\exp(2\sum_{p>P,\ p\mid e}1/p)`$. For pairs violating the first, assign to every such prime the pair weight

```math
w_{v,u,p}=\frac{1/p}{\sum_{l>P,\ l\mid e,\ l\ {\mathrm{prime}}}1/l}.
```

Elsewhere use zero weight. The weights sum to at most one per pair and are individually at most $`1/p`$.

Let $`S(s)`$ be the indicator of any grid hit. For $`J=p^{v_p(Q)+1}`$ average $`S`$ over the full shift orbit $`s+h/J`$, $`h\bmod J`$, and call the result $`S_p(s)`$. We claim

```math
\int(S_p-C_1\delta)_+\,ds\ll 1/(p\delta) \tag{6}
```

with fixed constants for $`p>P`$ and $`0<\delta\le1`$. Rows $`p\mid j`$ are invariant and cost $`O(\delta/p)`$ in total mean by counting. In the other rows, $`Qj/J`$ has reduced denominator $`p`$, so the shifts sample $`p`$ equally spaced phases with equal multiplicities. For $`Kp\delta/N\ge1/2`$, summing the upper bounds $`2K\delta/N+1/p`$ per row gives $`O(\delta)`$. Otherwise their average is bounded by

```math
p^{-1}\#\{1\le j\le CN:\|j pQ s\|\le Kp\delta/N\}.
```

Use the lattice $`(j,j p Q s-k)`$, $`j,k\in\mathbb Z`$, in the symmetric rectangle of half-widths $`CN,Kp\delta/N`$. If there are two independent points, the count is $`O(p\delta)`$ by the [planar lattice count in §2](outer.md) after scaling to a square. The determinant of the original lattice is one. Otherwise a count exceeding a sufficiently large fixed multiple of $`p\delta`$ requires a nonzero point in the rectangle shrunk by a factor of order $`p\delta`$. This follows by counting multiples of a primitive point. Such a point must have $`j\ne0`$ as the original vertical half-width is below $`1/2`$. Its probability is $`O(1/(p\delta))`$ by summing the expected counts for $`0<|j|\ll N/(p\delta)`$ with vertical error $`O(1/N)`$. Since $`S_p\le1`$, exceptional times cost $`O(1/(p\delta))`$. Together with the invariant rows this proves (6).

### Winners along a shift orbit

For $`w_{v,u,p}>0`$ we have $`p\mid e`$ and so $`J\mid v,u`$. Every sparse label divisible by $`J`$ that hits anywhere on the orbit persists as a raw hit throughout the orbit. At label $`v`$ the numerator changes from $`m`$ to $`m+h v/J`$. Away from $`p`$ its gcd with $`v`$ is unchanged. Put $`a=v_p(v/J)`$. If $`v_p(m)<a`$ the valuation stays constant, taking $`v_p(0)=\infty`$. Otherwise the valuation equals $`a`$ for all but one class of $`h\bmod p`$ since $`(v/J)/p^a`$ is a unit at $`p`$. Changing the lift across a period adds a multiple of $`v`$ and leaves the gcd unchanged.

The winner indicator is decreasing under enlargement of this gcd in divisibility order. Indeed a smaller gcd gives a multiple of the previous reduced denominator, which still cannot divide a slower label if the previous denominator did not. Thus every label winning anywhere on the orbit wins on at least a $`1-1/p`$ fraction of it. This uses the least-label rule even for slower labels outside $`W`$. Distinctness of centers persists since the centers translate together by $`h/J`$.

Among labels of $`W`$ divisible by $`J`$ call a label possible if it wins anywhere on this orbit in the common window. For a raw cap use raw hits instead, which persist on every shift. If $`L>2B`$ labels are possible, the average number of failures among them is at most $`L/p`$. Passage of the cap requires more than $`L/2`$ failures, so the cap passes on at most a $`2/p`$ fraction of the orbit.

In all cases let $`L_p`$ be the sum of $`w_{v,u,p}`$ over possible ordered pairs with distinct centers. This is invariant along the orbit and is dominated by the corresponding raw pair sum at every time. Thus

```math
\sum_p\mathbb E L_p\ll \delta^2
```

by the elementary nonzero-displacement bound and the normalization of the weights. The part with more than $`2B`$ possible labels costs $`O(\delta^2/P)`$ before normalization. On the remaining orbits $`L_p\le4B^2/p`$, so averaging the grid test and using (6) costs at most

```math
O(\delta^3)+O\left(B^2\sum_{p>P}\frac1{p^2\delta}\right).
```

Indeed the restricted $`L_p`$ is invariant, so its integral against $`S`$ equals that against $`S_p`$. Bound the part up to $`C_1\delta`$ by $`C_1\delta\sum_p\mathbb E L_p`$, and the excess by (6) times $`4B^2/p`$ for each prime. The total cost before normalization is

```math
O(\delta^2/P+\delta^3+B^2/(\delta P))=o(\delta^2).
```

This proves (5) uniformly in $`Q,N`$ for all large $`N`$.

## 3. Typical factorizations

Fix a small error tolerance $`\varepsilon>0`$. All choices in this section may depend on $`\varepsilon`$ and on the fixed cutoff $`B`$, independently of $`\delta`$. Write $`v/Q=z_v/R_v`$ in lowest terms. On (2), $`R_v\mid q`$ and $`z_v\le CN q\le CN^3`$. Also $`e=(z_v,z_u)`$, by [Pair geometry (8)](outer.md). Set

```math
l=(e,j),\qquad y'=D(j/l).
```

Except at normalized cost $`O(\varepsilon)+o_N(1)`$, we may impose the following restrictions.

* $`l\le N^\zeta`$ for $`\zeta=10^{-6}`$.
* With $`U=\eta\log N`$ as in [the sieve](sieve.md), $`d(y')\le N^\zeta`$, for an appropriately small fixed $`\eta\le\zeta/100`$.
* For the primes in the bins of [Random divisor logarithms](entropy.md), neither $`D`$ nor $`j`$ is divisible by $`p^2`$. Their parts at the remaining primes below those bins are bounded by a fixed constant.
* The pattern of $`y'`$ obeys the profile required by the sieve with fixed parameters $`a=1.6`$, $`A=3`$, and some fixed $`B_0`$.

### Controlling the excluded sets

For each assertion about a typical $`D`$ use (3) to compare to a uniform integer through $`\lfloor H\delta T\rfloor`$. For $`j`$ use (4) to compare to a uniform integer through $`\lfloor CN\rfloor`$. Both endpoints exceed $`N^{1/3000}`$ for large $`N`$ at fixed $`\delta`$. For either integer the mean logarithm of the part supported on primes $`\le N^\eta`$ is at most

```math
\sum_{p\le N^\eta}\frac{\log p}{p-1}\le \eta\log N+O(1),
```

by summing the probabilities of divisibility by prime powers. Choose $`\eta`$ sufficiently small in terms of $`\zeta,\varepsilon`$ so that, except at the stated cost, both logarithms are at most $`(\zeta/2)\log N`$ by Markov's inequality. Their sum bounds $`\log d(y')`$.

Although $`e`$ depends on both sparse labels, $`l\mid z_v`$. At fixed $`v`$ the integer $`z_v\le CN^3`$ has at most $`O(\log N)`$ prime divisors, so a uniform $`j`$ shares any prime above $`(\log N)^3`$ with $`z_v`$ with probability $`O((\log N)^{-2})`$. For the smaller primes the mean logarithm of the corresponding part of $`j`$ is $`O(\log\log N)`$. Thus (4) gives $`l\le N^\zeta`$ at negligible cost, with every prime of $`l`$ at most $`(\log N)^3`$.

Denote the lower logarithmic cutoff in [Random divisor logarithms §1](entropy.md) by $`W_*`$ to distinguish it from the speeds. Choose $`W_*`$ large enough for that chapter at $`a=1.6,\ A=3`$ and so that $`\sum_{p>\exp W_*}p^{-2}`$ costs at most the prescribed tolerance. This excludes repeated bin primes in either $`D`$ or $`j`$. Primes below the bins are at most $`\exp(\exp(1)W_*)`$. Their parts in $`D,j`$ can be bounded by a fixed constant with arbitrarily small loss by the same mean logarithm argument.

### Prefix counts

For a uniform integer through $`X`$ as above let $`L_t`$ count its distinct prime factors in the first $`t`$ bins. If $`R_t`$ is the sum of reciprocal primes there, then uniformly for $`1\le t\le m`$,

```math
R_t=t+O(1),\quad
\mathbb E L_t=R_t+O(N^\eta/X),\quad
\mathbb E (L_t)_2\le R_t^2.
```

The first estimate follows from the prime reciprocal sum. Rounding in the mean costs at most $`1/X`$ per prime. For the last estimate the joint probability of two distinct prime divisors is at most the product of their reciprocals. Since $`t=O(\log\log N)`$ and $`N^\eta/X`$ is bounded by a negative power of $`N`$, the variance is $`O(t+1)`$.

Outside probability below any prescribed tolerance, we thus have simultaneous bounds

```math
0.94 t-C_2\le L_t\le1.06 t+C_2
```

for a fixed sufficiently large $`C_2`$. In detail apply Chebyshev with relative slack $`0.02`$ about $`t`$ at integer times given by rounding up a geometric sequence of ratio $`1.02`$ starting at a large fixed threshold, and include the final time. The sum of the error probabilities is bounded by a constant divided by the threshold. Interpolate by monotonicity, allowing for the rounding, and cover earlier times by increasing $`C_2`$ using the first checked count.

Passing from $`D,j`$ to $`D,j/l`$ removes only primes $`\le(\log N)^3`$ off the preceding negligible set. The mean number of such primes dividing $`j`$ is $`O(1+\log\log\log N)`$, so this number is $`o(\log\log N)`$ in probability. Every prefix containing even one of these primes has $`U\exp(-t)\le3\log\log N`$, so $`t\ge (1-o(1))\log\log N`$. Thus at most $`0.1t`$ digits are removed in all prefixes, at negligible cost. Every further loss in counting only primes of exponent one in $`d(y')`$ costs at most $`2\omega(d_2)`$ in any prefix, where $`d(y')=d_1 d_2^2`$. The lower slope before subtracting this allowance is $`2(0.94)-0.1=1.78>1.6`$, and the upper slope is $`2(1.06)<3`$. This proves the required profile with $`B_0=2C_2+2`$.

### Counting possible determinants

Fix the label pair and $`y'\ne0`$. Use the score $`G`$ of [the row sieve](sieve.md) with the preceding profile and cutoffs. The number of possible $`D`$ in $`[\xi\delta T,H\delta T]`$ dividing $`|y'|`$ with these restrictions is

```math
\ll_{\varepsilon,\xi} G(y'). \tag{7}
```

Indeed the small primes outside the bins have bounded part and the primes above $`N^\eta`$ have a bounded total number of factors with multiplicity, since $`D j\ll N^3`$. On repeated primes in the pattern, exactly one copy must be assigned to $`D`$ by the squarefree restriction on both original integers. Each remaining prime is available to $`D`$ or its complementary factor. The logarithms assigned to $`D`$ from these primes must fall into an interval of length at most $`\log(H/\xi)`$, once the outside factors are chosen. Cover the interval by boundedly many unit intervals. For each, at most $`2^{\omega(d_1)}\mathcal C(d_1)=G(y')`$ subsets work by the definition of the concentration. The interval may depend on the entire factorization, which is why the maximum over positions is essential. No independence between the two marginals was used.

## 4. Summing the nonparallel rows

Use $`A,M_0,\Lambda_0,\Lambda_D(t)`$ from [Pair geometry §§1–2](outer.md), where $`A`$ denotes the primitive pair column. Choose a shortest vector $`F`$ of $`\Lambda_0`$, of maximum norm $`h`$. By the planar basis construction there, $`h^2\ll q`$, and we can complete $`F`$ to a basis $`F,G_0`$ with $`|G_0|_\infty\ll q/h`$. In the original basis write

```math
F=x_1 A+q\alpha M_0,\quad G_0=x_2 A+q\beta M_0.
```

The change of basis is unimodular, so $`(\alpha,\beta)=1`$. Also $`\alpha\ne0`$, since $`|A|_\infty\ge cNT`$ exceeds $`h\ll\sqrt q\le N`$ by a diverging factor.

The integer $`m_F`$ of Pair geometry §2 is $`e\alpha`$. By that section, outside a negligible set of pairs we may assume $`h`$ exceeds any fixed large cutoff and

```math
\sigma_{-1/2}(|e\alpha|)\le h^{1/16}. \tag{8}
```

More precisely, discard the exceptions to this bound above the fixed cutoff using [Pair geometry (4)](outer.md). Below it use progression sparsity. The upper limit of the exceptional normalized mass tends to zero as the cutoff tends to infinity, at fixed $`\delta`$.

The line of $`F`$ now costs negligibly. Apply [Pair geometry (6)](outer.md) with $`d=D`$, $`L=H/\xi`$ and exponent $`1/2`$. Using (8), the normalized cost at the pair is $`O_\xi(h^{-1/2+2/16})=O_\xi(h^{-3/8})`$, which tends to zero as the height cutoff increases.

### The other rows

A grid hit supplies $`Y=x A+q y M_0`$ of length at most $`H\delta q`$ with

```math
y=-D j,\qquad x\equiv-qt j\bmod e.
```

Thus the exact $`l=(e,j)`$ divides $`x,y`$. For any fixed candidate $`Y,D,j`$ satisfying these divisibilities, the congruence has probability $`l/e`$ over $`t\bmod e`$, since $`(q,e)=1`$. Use the uniform dominating measure (3). Divide by $`l`$ and write

```math
Y/l=i F+r G_0,\qquad -y'=\alpha i+\beta r.
```

Off the line already treated, the transverse index $`r`$ is nonzero. By Cramer's rule, using $`|\det(F,G_0)|=q`$,

```math
|i|\le M=C_3\delta q/(lh),\qquad
0<|r|\le K'=C_3\delta h/l
```

with a fixed sufficiently large $`C_3`$. A divisor $`l`$ with $`K'<1`$ gives nothing. By (2), $`h\ll\sqrt q`$ and $`l\le N^\zeta`$,

```math
M\gg\delta N^{1/4000-\zeta}\ge N^{10\zeta}
```

for large $`N`$ at fixed $`\delta`$. This permits the row sieve.

For fixed $`l,i,r,D`$ at most one $`j`$ can work, since $`j=ly'/D`$. First charge $`l/e`$ for candidates satisfying the exact gcd condition. Only then enlarge the candidate set by dropping the condition on $`j/l`$. By (7) the number of possible $`D`$ for each $`l,i,r`$ is bounded by a constant times $`G(y')=G(-y')=G(\alpha i+\beta r)`$. A candidate with $`y'=0`$ is impossible and $`G(0)=0`$.

For each label pair denote the remaining determinant and shift integral in (3) by $`I`$. Sum over $`l\mid e`$ and the indicated boxes. The union bound and [the row sieve (1)](sieve.md) give

```math
\begin{aligned}
  I &\ll_{\varepsilon,\xi}
    \frac1{\delta T}\sum_{\substack{l\mid e,\ l\le N^\zeta\\K'\ge1}}
    \frac le M K'
    \prod_{\substack{p\in\mathcal P,\ p\mid\alpha\\p>K'}}
    (1-1/p)^{-1}\\
  &\ll_{\varepsilon,\xi}
    \delta\sum_{\substack{l\mid e\\K'\ge1}}\frac1l
    \prod_{\substack{p\in\mathcal P,\ p\mid\alpha\\p>K'}}
    (1-1/p)^{-1}.
\end{aligned} \tag{9}
```

Indeed $`q=eT`$ gives $`(\delta T)^{-1}(l/e)MK'=C_3^2\delta/l`$.

### Remaining prime factors

For $`l\le \sqrt h`$, $`K'\ge C_3\delta\sqrt h`$. Since

```math
\sum_{\substack{p\mid\alpha\\p>K'}}p^{-1}
  \le (K')^{-1/2}\sigma_{-1/2}(|\alpha|)
  \ll \delta^{-1/2}h^{-3/16},
```

the product is bounded by an absolute constant when the height cutoff is sufficiently large at fixed $`\delta`$. Sum $`1/l`$ by (5). For $`l>\sqrt h`$ use

```math
\prod_{p\mid\alpha}(1-1/p)^{-1}\ll\sigma_{-1/2}(|\alpha|),\qquad
\sum_{\substack{l\mid e\\l>\sqrt h}}\frac1l
  \le h^{-1/4}\sigma_{-1/2}(e).
```

The first inequality follows from $`1/(p-1)\le p^{-1/2}`$ for $`p\ge3`$, absorbing the prime two in the constant. Both divisor sums are individually at most $`\sigma_{-1/2}(|e\alpha|)`$. By (8) their product times $`h^{-1/4}`$ is $`O(h^{-1/8})`$, with no coprimality assumption on $`e,\alpha`$. Thus (9) is at most $`O_{\varepsilon,\xi}(\delta\log(2P))`$, with constants independent of $`\delta`$.

## 5. Order of limits

The three outer ranges cost zero in the iterated limit by [Pair geometry (2)](outer.md). At fixed $`\xi,\varepsilon`$ the normalized loss from §1 and the typicality exclusions is $`O(\xi+\varepsilon)+o_N(1)`$. The prime exclusion in §2 is $`o_{\delta\downarrow0}(1)`$ uniformly in the inner limit. At fixed $`\delta`$ send $`N\to\infty`$ and then the shortest-height cutoff to infinity in §4. The remaining upper bound is $`O_{\varepsilon,\xi}(\delta\log(2\delta^{-5}))`$. Send $`\delta`$ to zero, then $`\varepsilon,\xi`$ to zero. This gives (1).

The [shared-center argument](README.md#shared-centers) permits any grid hit under the cap. The [probability theorem](README.md#removing-the-cap-for-probabilities) then follows by a tail estimate on the count of distinct centers.
