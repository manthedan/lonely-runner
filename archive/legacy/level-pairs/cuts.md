# Fast and unequal-gcd cuts with three variable intervals

[Main results and proof index](README.md)

These estimates supplement [the sparse triple bound](../joint-moments/triples.md#1-an-upper-bound-at-three-different-centers). They use a cap before any elections, which is available on a compact set after truncating the raw sparse counts. All constants in this chapter can depend on the fixed cap, interval bounds and polynomial bound for the labels.

## 1. Setup and a nonnegative sieve

Use three lists of $`O(N)`$ positive integers $`\le N^C`$ each, distinct within each list. For each label $`v`$ take a possibly empty interval $`I_v\subset[-K,K]`$ and a winner mask $`f_v(n)`$ at numerator $`n`$, or the constant one. Different positions can use different data. A winner mask excludes divisibility of $`n`$ by any of a prescribed collection of divisors of $`v`$. Write $`\ell_v=|I_v|`$, $`\omega_v=v^{-1}\sum_{n\bmod v}f_v(n)`$. Use uniform real time $`t`$ modulo one.

Let $`0\le S(x,y,z;t)\le1`$ be supported on three distinct labels hitting at three distinct centers, all three masks equal to one, each $`N(vt-n)\in I_v`$. Suppose the total number of **raw** hits in the three lists at centered radius $`K/N`$ is at most $`B`$ whenever $`S>0`$. Label repetitions across lists may be counted separately. We further require $`S=0`$ unless every pair in the triple has height $`\max(v,w)/\gcd(v,w)\ge N^{1+\delta}`$ for a fixed $`\delta>0`$.

Fix $`0<\epsilon<1`$. Cut the products of dyadic label classes with one speed faster by $`N^\epsilon`$ as in [A single faster speed](../triple-heights/fast.md). In the remaining products cut triples for which any pair gcd exceeds or equals $`N^\epsilon`$ times the triple gcd. For the family $`\mathcal D`$ removed by these two rules,

```math
\sum_{\mathcal D}\int S(x,y,z;t)\,dt
  \le \sum_{\mathcal D}
  \frac{\ell_x\ell_y\ell_z}{N^3}\omega_x\omega_y\omega_z+o(1). \tag{1}
```

We use all distinct ordered triples on the right, without requiring the pair lower bounds there. The error is uniform in all choices of masks, intervals and scores. In particular $`\epsilon`$ may tend to zero sufficiently slowly.

Set $`T=\exp((\log\log N)^3)`$ and write

```math
f_v(n)=\sum_{d\mid(v,n)}\lambda_{v,d},\qquad
F_v(n)=\left(\sum_{\substack{d\mid(v,n)\\d\le T}}\lambda_{v,d}\right)^2
  =\sum_{\substack{d\mid(v,n)\\d\le T^2}}\gamma_{v,d}.
```

By Möbius inversion $`|\lambda_{v,d}|\le \tau(d)`$, with $`\tau`$ the divisor function. If $`f_v(n)=1`$, then $`f_v(e)=1`$ for every $`e\mid(v,n)`$, so all terms except $`d=1`$ vanish, even after truncation. Thus $`F_v\ge f_v`$ pointwise. Its coefficients and their absolute sum are $`N^{o(1)}`$ uniformly. Let $`\Omega_v`$ be its mean over numerators modulo $`v`$. On $`(v,n)\le T`$ the square is exact. At any other numerator the square is at most $`\tau((v,n))^4`$. Therefore

```math
0\le \Omega_v-\omega_v\le \sum_{\substack{d\mid v\\d>T}}\frac{\tau(d)^4}{d}=o(1).
```

Indeed multiply by $`(d/T)^{1/\log\log N}`$ and extend over all numbers supported on the primes of $`v`$. The logarithm of the resulting Euler product is $`O(\log\log N)`$, by summing $`O(p^{-1+1/\log\log N})`$ up to $`(\log N)^2`$ and using the $`O_C(\log N)`$ count of larger prime factors. The prefactor is $`\exp(-(\log\log N)^2)`$.

Let $`P_v`$ be the raw indicator for the chosen interval times $`F_v`$ at its numerator. Each term $`d`$ of the expansion is a raw test at $`v/d`$ with interval $`I_v/d`$, times its coefficient. In particular $`\int P_v=\ell_v\Omega_v/N`$. For a pair of height at least $`N^{1+\delta}`$,

```math
\int P_xP_y=
  \ell_x\ell_y\Omega_x\Omega_y/N^2+O(N^{-2-\delta+o(1)}).
\tag{2}
```

In fact for any two speeds $`v,w`$ and any intervals in $`[-K,K]`$, the raw error from independent means is $`O_K(1/(NH(v,w)))`$. The shifted overlap of the two real intervals in time has variation at most twice the shorter length. At mesh $`1/\operatorname{lcm}(v,w)`$ a sum differs from the integral times the inverse mesh by at most that variation. Include the multiplicity $`\gcd(v,w)`$, as in [the pair calculation](../triple-heights/gcd.md#1-conditional-raw-counts). Passing to $`x/d,y/e`$ reduces height by at most $`T^2`$, proving (2).

## 2. One fast label

In one removed product rename the slower positions $`x,y`$, of speeds $`\le M`$, and the fast position $`z`$, of speeds $`\ge N^\epsilon M`$. Take the cell length $`\Delta=1/\lceil N^{1+\epsilon/2}M\rceil`$. For a suitable common translation of the partition,

```math
\left\|\mathbb E\left[\sum_z P_z\mid{\mathrm{cell}}\right]
  -\sum_z\ell_z\Omega_z/N\right\|_2
  \le N^{-\epsilon/4+o(1)}.
```

Indeed first use sliding intervals of length $`\Delta`$. For each fixed divisor in the expansion, the resulting fast speeds $`v`$ are distinct and at least $`N^{\epsilon-o(1)}M`$. The shifted overlap at speeds $`v,w`$ convolved with the autocorrelation triangle has variation $`O_K(1/(\Delta N^2 vw))`$ by the variation of the triangle and integral of the overlap. Thus the summed variance error is at most

```math
\frac{N^{o(1)}}{\Delta N^2}
\sum_{v,w}\frac{\gcd(v,w)}{vw}
  \le N^{-\epsilon/2+o(1)}
```

using $`\sum_{w\le v}\gcd(v,w)/v\le\tau(v)`$ and the speed lower bound. This includes all coefficient weights by absolute values at that fixed divisor. Sum the norms over $`N^{o(1)}`$ divisors. Average the squared norm over translations as in [the cell estimate](../triple-heights/fast.md#averaging-the-fastest-list).

Omit scores when a slower hit interval fails to contain the cell. This costs at most $`O(B^2)`$ times the sum of lengths of slower endpoint neighborhoods of radius $`\Delta`$, hence $`O_B(NM\Delta)`$. On each remaining cell form a core majorant by counting all ordered slower pairs of height $`\ge N^{1+\delta}`$ whose two hit intervals contain the cell, with weights $`F_x F_y`$ at the two numerators. Set the majorant to zero whenever more than $`B`$ hits of the slower positions contain the cell. This restriction loses no desired score and gives a norm bound $`B^2 N^{o(1)}`$. The product of the majorant with $`\sum_z P_z`$ dominates all remaining scores on this product. Use the cell estimate and Cauchy, then bound each pair integral by (2). This proves (1) for these products after summing the logarithmically many choices and replacing the $`\Omega_v`$ by $`\omega_v`$.

## 3. Different pair gcds

Apply [the partition and truncated tests](../triple-heights/gcd.md#3-partition-and-truncated-divisibility-tests) to the remaining dyadic products, with $`\rho=\epsilon/20`$. In brief, a divisor is frequent when it divides at least $`N^{1-\rho}`$ labels in the union. There are at most $`N^{\rho+o(1)}`$ such divisors and at most $`N^{2-\rho+o(1)}`$ pairs whose gcd is not frequent. These pairs cost $`o(1)`$ by the cap and the centered distinct-center bound $`4K^2/N^2`$.

Assign a triple to the first qualifying pair in a fixed order of positions. Rename it $`x,y`$ and put

```math
g=\gcd(x,y),\qquad b=\gcd(g,z),\qquad g/b\ge N^\epsilon.
```

Fix the product, positions, frequent $`g`$ and $`b\mid g`$. Earlier pair tests impose $`\gcd(x,z)<bN^\epsilon`$ or the analogous constraint on $`y,z`$. Replace each by the square of the Möbius expansion of its threshold restricted to frequent divisors, exactly as in the cited partition. Write $`F_*`$ for the product of these replacements. It is nonnegative, bounded by $`N^{o(1)}`$, exact when every pair gcd is frequent and has an expansion into $`N^{4\rho+o(1)}`$ terms of the form $`A(x,y)1_{z\in Z'}`$ with $`|A|\le N^{o(1)}`$.

At $`\theta=gt`$ consider all labels in the two core positions divisible by $`g`$ and test the original intervals at projected speeds $`v/g`$. Set $`Q_{xy}(\theta)`$ equal to the ordinary pair indicator for the prescribed roles and height bound, made zero if more than $`B`$ projected hits occur. These core hits occur on every lift. The integrated expression to bound, after extending to pairs with other gcds possibly infrequent, is

```math
\sum_{x,y,z} F_* \int Q_{xy}(gt) F_x(n_x) F_y(n_y) P_z(t)\,dt. \tag{3}
```

Use actual numerators at $`t`$ where the core indicator is nonzero.

We can replace $`P_z`$ in (3) by $`\ell_z\Omega_z/N`$ with aggregate error at most $`N^{5\rho-\epsilon/2+o(1)}`$ over all groups. To see this, expand $`F_*`$ and all three numerator squares, using divisors $`d\mid x,e\mid y,f\mid z`$ respectively. For these divisors condition on $`g't`$ with

```math
g'=\frac{g}{\gcd(g,de)}.
```

Then $`g'\mid x/d,y/e`$. Thus the tests $`d\mid n_x,e\mid n_y`$ are invariant under this projection, and $`Q_{xy}(gt)`$ remains visible. The resulting sum on the core side has norm at most $`B^2 N^{o(1)}`$ for each expansion term. On the remaining side the speeds $`w=z/f`$ are distinct at fixed $`f`$ and

```math
D_w=g'/\gcd(g',w)\ge N^{\epsilon-o(1)}.
```

The raw count at these speeds with intervals $`I_z/f`$, weighted by their bounded-by-$`N^{o(1)}`$ coefficients, has projected deviation from its mean of norm at most $`N^{-\epsilon/2+o(1)}`$. Indeed the proof of [conditional count estimate (2)](../triple-heights/gcd.md#1-conditional-raw-counts) applies. At $`a=w/\gcd(g',w)`$ and the corresponding $`a',D_{w'}`$ the translated interval overlap gives absolute mesh error

```math
O_K\left(\frac{\gcd(a,a')}{N\max(D_{w'}a,D_w a')}\right)
```

by the same variation estimate as in (2). There are at most $`\tau(g')^2`$ denominator pairs, and at a fixed denominator the numerators $`a`$ are distinct, so the divisor sum of §2 gives the stated norm. Apply Cauchy, count all choices of divisors and expansion terms and sum over at most $`N^{\rho+o(1)}`$ groups. This proves the replacement claim.

Recombine all signed expansions **before** estimating the main term. Now $`F_*`$ is nonnegative. Each core integral is bounded by (2), multiplied by the independent $`z`$ mean. On triples with all gcds frequent the coefficients $`F_*`$ implement the exact disjoint cuts. For triples with a rare pair the main term is $`O(N^{-3+o(1)})`$ each, with at most three choices of the qualifying pair. Repeated labels in the core are excluded by the pair height and the third label is different since $`b<g`$. Summing and replacing $`\Omega`$ by $`\omega`$ proves (1).
