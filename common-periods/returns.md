# Short reduced ratios and coincidences after translating time

[Main results and proof index](README.md)

Use the setting of [Transferring approximate periods](transfer.md). This chapter, together with [the gcd argument](gcd.md), supplies (6) there. Write

```math
L=\log N,\qquad R=\log L,\qquad
  \frac{\log Y}{R^2\log A}\longrightarrow\infty,\qquad
  \frac{\log A}{R\log R}\longrightarrow\infty. \tag{1}
```

These estimates hold at the parameters of [Transfer §2](transfer.md#2-choosing-the-resonant-rows). We have $`Y^{600}\le H=\lfloor H^*\rfloor\le X`$. Every far speed fails to have an approximation

```math
|v\vartheta-a/q|\le Y/(NH^*),\qquad 1\le q\le Y. \tag{2}
```

Here the angle is the one **after** multiplication by $`D`$ in the transfer. Thus we measure the translation by $`m`$ times this angle, with no further multiplier. Errors of size $`o(A^{-M})`$ below are for any fixed $`M>0`$.

Pass to a subsequence with $`\log X/\log N`$ converging. If the limit is positive, the whole far count can be handled without merging any centers. Indeed $`Y`$ is at least a fixed positive power of $`N`$. Use the conditional Fourier calculation of [the gcd argument §3](gcd.md#3-removing-groups-of-bounded-normalized-size) on the entire far list, taking $`K=\lceil N Y^{1/16}\rceil`$. That calculation of the exceptional frequencies uses only (2), $`d\le A^M=Y^{o(1)}`$, $`H\ge Y^{600}`$ and $`Y\le N`$. For the $`O(N Y^{-1/3})`$ exceptional harmonics per label, use the bound $`2/N`$ on each coefficient. For the others through $`K`$ use the factor $`O(Y^{-1/5})`$ there. At every frequency through harmonic $`N^3`$ the multiplicity is at most the divisor count of a polynomially bounded integer, hence $`N^{o(1)}`$. For higher harmonics use multiplicity at most $`N`$. Thus by Parseval and Cauchy the variance of the conditional average is

```math
\ll N^{o(1)}(Y^{-1/3}+Y^{-2/5}+N/K)+1/N=o(A^{-M}).
```

The last term uses $`N^2\sum_{k>N^3}k^{-2}=O(1/N)`$. This suffices by the last paragraph of §4.

It remains to work with $`X=N^{o(1)}`$.

## 1. Pair expansion

Take the sublist $`W`$ left after the extractions in [the gcd argument](gcd.md). In this chapter its special properties will enter only in the last step. On each rational center modulo one for the speeds in $`W`$ keep the least speed, which wins the whole interval at that center. Let $`I_v(t)`$ indicate a winning hit of $`v`$. Write

```math
C_W(t)=\sum_{v\in W} I_v(t),\qquad \mu_W=\int C_W(t)\,dt\le2|W|/N.
```

Given a residue $`c\bmod d`$, $`1\le d\le A^M`$, sample $`m,m'`$ independently and uniformly from that class in $`[0,H)`$. Expand the second moment in $`t`$ of the conditional average of $`C_W(t+m\vartheta)`$. By translation invariance it equals the average over $`j=m'-m`$ of

```math
\sum_{v,w\in W}\int I_v(t)I_w(t+j\vartheta)\,dt. \tag{3}
```

The weight of $`j=0`$ is $`O(d/H)`$ and the sum then is at most six, since winners have distinct centers and each ordered pair of distinct centers in the two grids costs in total at most $`4/N^2`$ by [the pair displacement bound](../short-relations/moments.md#1-two-nearby-times). This gives $`o(A^{-M})`$. For nonzero $`j`$ we have $`1\le |j|\le H=N^{o(1)}`$.

Represent an overlap by the nearest integer numerators $`u`$ at $`v t`$ and $`u'`$ at $`w(t+j\vartheta)`$, using consistent real lifts. Call it **aligned** if some rational $`r`$ satisfies

```math
\frac{u'}w-\frac u v=j r,\qquad
|v\vartheta-vr|,\ |w\vartheta-wr|\le N^{-1+1/20},\qquad
\operatorname{den}(vr),\operatorname{den}(wr)\le N^{1/20}. \tag{4}
```

The denominator is in lowest terms. For a fixed label the rational $`vr`$ in this range, if present, is unique by spacing. The essential issue is to bound alignments after summing over nonzero shifts. We first dispose of other overlaps at small pair height.

## 2. Small pair height

Write $`\mathcal H=\max(v,w)/\gcd(v,w)`$ and $`\rho=1/16000`$. For every fixed nonzero shift in our range the contribution of unaligned overlaps to (3) from

```math
\mathcal H<N^{1-\rho}
```

is $`O(N^{-\gamma/4})`$ for $`\gamma=10^{-6}`$. We may bound by raw intervals. Put $`g=\gcd(v,w)`$ and $`\ell=\operatorname{lcm}(v,w)`$. The determinant

```math
n=\ell(u'/w-u/v)\in\mathbb Z
```

satisfies $`|n-\ell j\vartheta|\le2\mathcal H/N`$. There is at most one such integer for large $`N`$. At fixed determinant there are $`g`$ pairs of numerator classes modulo a period, with intersection length at most $`2/(N\max(v,w))`$ per class. Thus one pair of labels costs at most $`2/(N\mathcal H)`$.

Test each label $`v`$ for a rational $`a_v/q_v`$ in lowest terms with $`q_v\le N^\gamma`$ and $`|v\vartheta-a_v/q_v|\le N^{-1+\gamma}`$. If both tests succeed then $`n`$ is within

```math
2\mathcal H/N+|j|\mathcal H N^{-1+\gamma}<N^{-\gamma}
```

of both $`j(w/g)a_v/q_v`$ and $`j(v/g)a_w/q_w`$. Hence both rationals equal $`n`$. This gives (4) with $`r=a_v/(q_v v)`$. Thus for an unaligned overlap at least one test fails.

Fix a failing $`v`$ on either side. Write $`d_1=v/g`$, $`k=w/g`$ and sort $`\mathcal H`$ into $`T\le\mathcal H<2T`$ with $`T`$ dyadic. There are at most $`\tau(v)=N^{o(1)}`$ choices of $`d_1`$ and then $`w`$ is determined by $`k`$. We need

```math
1\le k\le 2T,\qquad \|k j v\vartheta\|\le4T/N.
```

For $`T\le N^{\gamma/2}`$ this is impossible, since the nearest integer divided by $`kj`$ would pass the test. Otherwise take a reduced Dirichlet approximant to $`jv\vartheta`$ of denominator $`q\le Q=\lceil N^{1-\gamma/2}\rceil`$ and error at most $`1/(q Q)`$. Then $`q>N^{\gamma/2}`$, since dividing the approximation by $`j`$ would otherwise pass the test. In each block of $`q`$ successive indices the phases are within $`1/q`$ of a translated grid, by starting at the first index and accumulating the error. Hence the number of possible $`k`$ is

```math
O((T/q+1)(1+qT/N))\ll T N^{-\gamma/2}.
```

This uses $`T<N^{1-\rho}`$. Multiply by the pair cost, sum on $`d_1,T,v`$ and allow either choice of failing side to obtain the claim.

## 3. Aligned overlaps of any height

We bound (3) on alignments, averaged over $`j\ne0`$ with the original probabilities, by $`o(A^{-M})`$. The conclusion is uniform in the class and does not need small pair height.

For each rational $`r=r_0/s`$ occurring in (4), use lowest terms with $`s>0`$. For a label $`v`$ assigned this rational set

```math
q_v=\operatorname{den}(vr)=s/\gcd(s,v),\qquad a_v=vq_v/s.
```

Thus $`(a_v,q_v)=1`$, $`q_v\le N^{1/20}`$ and $`s\le N^{C+1/20}`$. This use of $`q_v`$ refers only to far rows and is independent of the notation for resonant rows in the transfer. Work separately in each rational group and use $`t=(x+y)/s`$ with $`x`$ uniform on $`[0,1)`$ and $`y`$ uniform modulo $`s`$. For a hit at $`v`$ put

```math
b_v=q_v u-a_v y,\qquad z=b_v/a_v.
```

Its interval and residue requirements are

```math
|x-z|\le q_v/(Na_v),\qquad a_v y\equiv-b_v\pmod{q_v}.
```

The corresponding requirements at $`w`$ are

```math
|x+s j(\vartheta-r)-z'|\le q_w/(Na_w),\qquad
a_w(y+jr_0)\equiv-b_w\pmod{q_w},
```

with $`b_w=q_w u'-a_w(y+jr_0)`$ and $`z'=b_w/a_w`$. Alignment means $`z=z'`$ exactly. At a common projected center $`z`$ the congruences are $`y\equiv-z\bmod q_v`$ and $`y+jr_0\equiv-z\bmod q_w`$, using the inverse of the denominator of $`z`$ in each congruence.

For fixed $`q`$ at $`z`$ only the least $`v`$ with $`q_v=q`$ and $`a_v z\in\mathbb Z`$ can win. Indeed its actual center is $`(z+y)/s`$ for the first time, and $`(z+y+jr_0)/s`$ for the second, the same for all competitors with this $`q`$ on the given side. The congruences are identical, and the least speed has the widest interval. This deletion introduces no multiplicity from different numerators. The projected grids are periodic of period one. At a coincident center integrate in $`x`$ over a full period and sum all its integer lifts. The resulting overlap is at most

```math
2\min\{q_v/(Na_v),q_w/(Na_w)\}.
```

The congruence probability over $`y`$ is $`g_0/(q_v q_w)`$ if $`g_0=\gcd(q_v,q_w)`$ divides $`j`$, and zero otherwise, by CRT and $`\gcd(r_0,s)=1`$. This probability is unchanged by the common integer lift.

First count alignments with both $`q_v,q_w\le Y`$. By (2) one has

```math
\min(v,w)|\vartheta-r|>Y/(N H^*).
```

The overlap implies $`|j||\vartheta-r|\le2/(N\min(v,w))`$. Thus $`|j|<2H^*/Y`$. The probability of such shifts is $`O(1/Y+d/H)`$ by counting differences within the residue class. For any fixed shift (3) is at most six by Cauchy and the diagonal bound, giving $`o(A^{-M})`$.

For the other alignments take $`q_w>Y`$ by allowing either order. On the class of shifts the probability of $`j\ne0,\ g_0\mid j`$ is at most $`2d/g_0`$. Indeed the difference of the indices within the class must be a nonzero multiple of $`g_0/\gcd(g_0,d)`$. Thus the averaged congruence probability is at most $`2d/(q_v q_w)`$. Bound the overlap just by $`2q_v/(Na_v)`$. For each projected center of $`v`$ the sum of $`1/q_w`$ over possible winning partners is at most

```math
\sum_{\substack{q\mid s\\q>Y}}1/q
  \le Y^{-1/R}\prod_{p\mid s}(1-p^{-1+1/R})^{-1}
  \le Y^{-1/R} R^{O_C(1)}. \tag{5}
```

For $`p\le L`$ this follows by $`p^{1/R}\le e`$ and $`\sum_{p\le L}1/p=O(\log R)`$. For $`p>L`$ use $`O_C(L/R)`$ factors each contributing $`O(1/L)`$ to the logarithm. The loss $`d`$ causes no difficulty since $`Y^{1/R}`$ grows faster than every fixed power of $`A`$. Each $`v`$ has $`a_v`$ projected centers per period at cost $`2/(Na_v)`$ apiece before this extra factor. Summing proves the desired bound.

## 4. Combining the estimates

For a far list with additive energy at most $`N^{3-\kappa}`$ for a fixed $`\kappa>0`$, there is already a short completion. Decrease $`\rho`$ and $`\gamma`$ if necessary in §2 so $`0<\rho<\kappa/8`$ and $`0<\gamma<\rho/10`$. For the intermediate range $`N^{1-\rho}\le\mathcal H\le N^{1+\kappa/2}`$ there are at most $`N^{2-\kappa/8+o(1)}`$ ordered pairs. Indeed for a fixed first label and gcd, the divided second labels lie in $`[1,N^{1+\kappa/2}]`$, hence number at most $`(2N^{1+\kappa/2}N^{3-\kappa})^{1/4}`$ by Cauchy on their sums. There are at most $`N^{o(1)}`$ gcd choices. Each pair costs $`O(N^{-2}+1/(N\mathcal H))`$ by counting the possible integers $`n`$ in §2, so this range is negligible by a power.

Above $`N^{1+\kappa/2}`$ the shifted correlation of the two winning indicators equals the product of their means up to $`N^{o(1)}/(N\mathcal H)`$. To see this expand each winning mask, a function of $`\gcd(u,v)`$, by Möbius inversion in the tests $`b\mid u,\ b\mid v`$. This costs at most $`\tau(v)^2`$ in absolute coefficients. One such test reduces to the unmarked speed $`v/b`$ at radius $`1/(Nb)`$ in phase, and similarly for $`w`$. The sum of the overlaps differs from the product of their means by at most $`4\gcd(v/b,w/b')/(N\max(v,w))`$. Indeed the real interval overlap has variation at most $`4/(N\max(v,w))`$, and we sum it on a translated lattice of mesh $`1/\operatorname{lcm}(v/b,w/b')`$ with multiplicity $`\gcd(v/b,w/b')`$. This proves the estimate. In this case take $`W`$ to be the entire far list.

In general apply [the gcd argument](gcd.md). It treats the pairs with $`\mathcal H\ge N^{1-\rho}`$ in the remaining list $`W`$, bounding their unaligned terms in (3) by $`\mu_W^2+o(A^{-M})`$. In either case the four bounds give variance $`o(A^{-M})`$ for the class average of $`C_W`$, for every fixed $`M`$. Adding the raw counts of the extracted groups as justified there preserves this estimate by the triangle inequality. This nonnegative sum detects every far hit and has mean $`\beta\le\beta_f`$ before restricting time to a class.

Use $`M`$ sufficiently large in terms of $`F`$ and apply Chebyshev with threshold $`A^{-F/100}`$. The union over at most $`O(A^{2F/1000})`$ classes costs $`o(1)`$. The proportion of $`m`$ in a class is $`d^{-1}(1+O(d/H))`$. This proves [Transfer (6)](transfer.md#3-what-is-required-of-the-far-rows).
