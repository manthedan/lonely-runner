# A growing number of small rational directions

[Main results and proof index](README.md)

Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers, $`C`$ fixed, with hits $`\|vt\|\le1/N`$ at uniform time $`t`$ on the circle. Suppose that all but $`o(N)`$ speeds partition into $`K\le N^{1-\epsilon}`$ lists $`W_i`$, where $`\epsilon>0`$ is fixed, and

```math
\max_i |W_i|=o(N).
```

Let $`B_i=\max W_i`$ and take rationals $`r_i`$ with denominators $`s_i`$. Assume $`\operatorname{den}(v r_i)\le N^{o(1)}`$ uniformly on $`W_i`$. Assume in addition one of the following.
* The $`r_i`$ are distinct and for some common $`\theta`$,

```math
B_i|\theta-r_i|\le N^{-1+o(1)}
  \quad\text{for all }i. \tag{1}
```

* We have $`K^2\le N^{1-\epsilon}`$ and

```math
\operatorname{lcm}(s_i,s_j)\ge N^{1-o(1)}\min(B_i,B_j)
  \quad(i\ne j). \tag{2}
```

* Condition (2) holds and the groups partition into two families of sizes $`K_1,K_2`$. Within each family the directions are distinct and satisfy $`B_i|\theta-r_i|\le N^{-1+o(1)}`$ with a common $`\theta`$ for that family. The two families may use different real numbers. We require

```math
\max(K_1\sqrt{K_2},K_2\sqrt{K_1})\le N^{1-\epsilon}.
```

Then the probability of no hit is bounded below away from zero. Indeed (1) implies (2) by rational spacing. The proof uses a nonnegative Fourier majorant to control the third moment from different groups. Excluding large intersections with a common grid gives an asymptotic for the second moment. A cubic polynomial then forces almost all counts onto one and four, contradicting the existence of two consecutive counts with positive probabilities.

## 1. Spacing and common grids

Discard the exceptional speeds at cost $`o(1)`$ in probability, and suppose on a subsequence that the remaining list almost covers.

For each fixed $`A>0`$, uniformly over positive integers $`g`$, we claim

```math
|V\cap g[AN]|=o_A(N), \tag{3}
```

where $`[AN]`$ comprises the positive integers up to $`AN`$. Suppose there are $`\gg N`$ speeds $`v=ga`$ in this grid. We may restrict to $`a\gg N`$ while retaining $`\gg N`$ of them. Discard groups containing fewer than $`N^{\epsilon/2}`$ of these speeds. This loses $`o(N)`$ speeds by the bound on $`K`$.

For every remaining group put $`d_i=s_i/\gcd(g,s_i)`$. At each selected $`v=ga`$ in it, we have $`d_i\mid a q_v`$ with $`q_v=\operatorname{den}(v r_i)\le N^{o(1)}`$. Hence at most $`N^{1+o(1)}/d_i`$ distinct $`a`$ occur in the group, by counting possible products $`a q_v\le N^{1+o(1)}`$ and using the divisor bound on each. Thus $`d_i\le N^{1-\epsilon/2+o(1)}`$. For any two remaining groups

```math
\operatorname{lcm}(s_i,s_j)\le g d_i d_j
  \le g N^{2-\epsilon+o(1)}.
```

But $`B_i,B_j\gg gN`$ contradict this by (2). There must be at least two groups since none has size comparable to $`N`$. This proves (3).

## 2. Counts and a Fourier majorant

Retain only the interval belonging to the smallest speed at each center in the whole list, so distinct retained intervals have distinct centers. Write $`X_i`$ for the count of retained hits belonging to $`W_i`$. Let $`X=\sum X_i`$, $`\mu_i=\int X_i`$, $`\mu=\sum\mu_i`$ and $`u_i=2|W_i|/N`$. We have

```math
\mu_i\le u_i,\qquad \sum u_i\le2,\qquad \max_i u_i=o(1).
```

In particular

```math
\sum_i \int X_i(X_i-1)\le \sum_i u_i^2=o(1), \tag{4}
```

since distinct centers on two rows contribute at most $`4/N^2`$ to their overlap, by the nonzero-displacement estimate of [the packing theorem](../torus-lines/packing.md#4-all-speed-scales).

By (3) and [the scale-mass reduction](../scale-mass/README.md#2-reduction-to-large-reduced-ratios), we may delete labels of retained mass $`o(1)`$ while keeping the original masks to ensure that $`H(v,w)=\max(v,w)/\gcd(v,w)`$ is larger than any fixed multiple of $`N`$ except on $`o(N^2)`$ pairs. This preserves (4) and almost coverage. Use $`X_i,X,\mu_i,\mu`$ for the counts and means after this deletion. The [marked pair correlation there](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) gives

```math
\int X(X-1)=\mu^2+o(1). \tag{5}
```

Indeed normalize each real overlap kernel by dividing the displacement by the larger of the two full interval lengths and dividing the overlap by the smaller length. The resulting test is decreasing on the positive axis, bounded by one and supported on $`[0,1]`$, with integral $`1/2`$. Sum the two orientations in the cited formula (6).

We construct majorants $`X_i^+\ge X_i`$ with

```math
\sum_i\int(X_i^+-X_i)=o(1),\qquad
\|X_i^+\|_2\le N^{o(1)}\sqrt{u_i}.
\tag{6}
```

They have negligible Fourier tails past $`N^{1+o(1)} B_i`$, nonzero coefficients at most $`N^{-1+o(1)}`$, and all supported frequencies $`n`$ satisfy $`\operatorname{den}(n r_i)\le N^{o(1)}`$.

For each speed $`v`$ let $`f(g)`$, $`g\mid v`$, be its mask on numerators $`h`$ with $`g=\gcd(h,v)`$. This function is nonincreasing under divisibility, since increasing $`g`$ can only make the center eligible on more of the smaller speeds. Write

```math
f(g)=\sum_{d\mid g} a_d,\qquad |a_d|\le\tau(v)
```

by Möbius inversion.

Choose $`D=N^{o(1)}\to\infty`$ so large that $`\tau(v)^4=o(D)`$ uniformly, with $`D`$ above any fixed power of $`\log N`$. Define

```math
f^+(g)=\sum_{\substack{d\mid g\\d\le D}}a_d
  +2\tau(v)^2\sum_{\substack{d\mid g\\D<d\le D^2}}1.
```

If the second sum is nonempty, this is at least one. Otherwise the part $`g_0`$ of $`g`$ supported on primes at most $`D`$ is at most $`D`$, since a partial product first exceeding $`D`$ would lie in the second range. Thus $`f^+(g)=f(g_0)\ge f(g)`$. For a uniform numerator the mean difference is at most $`O(\tau(v)^3/D)=o(1)`$ by averaging the omitted terms and the added terms. In particular no bound on the distribution of prime factors of the speeds is required.

Use these majorant masks with the upper smoothing of [the two-direction argument §4](../period-two/two.md#4-low-order-test-functions), with dilation tending to one and smoothing parameters chosen as there. The change from smoothing is $`o(1)`$ in total mass. The expansion for each $`v`$ is a combination of full subgrids $`v/d`$ for $`d\le D^2`$ with coefficients bounded by $`N^{o(1)}`$. Thus its frequencies are multiples of $`v/d`$, giving the order bound in (6). At each polynomially bounded nonzero $`n`$, the total number of possible $`v,d`$ contributing is $`N^{o(1)}`$, since $`v/d\mid n`$. Each term has coefficient at most $`N^{-1+o(1)}/d`$ by the smoothing transform. For each subgrid keep the harmonics $`|k|\le Nd N^{o(1)}`$ as in [the same calculation](../period-two/two.md#4-low-order-test-functions), with negligible uniform error, say $`O(N^{-20(C+1)})`$ by increasing the smoothing order. Hence the number of nonzero frequencies retained on group $`i`$ is at most $`|W_i| N^{1+o(1)}`$. Parseval yields (6).

## 3. Distinct groups in the third moment

We record an elementary rational counting fact. Given $`K`$ distinct rationals $`r_j`$ and a reference rational $`b`$, suppose all nonzero differences of these rationals, including differences from $`b`$, have numerator and denominator bounded by fixed powers of $`N`$. For any integer $`n\ne0`$ of polynomial size, the number of ordered pairs $`j\ne k`$ for which

```math
n\,\frac{b-r_k}{r_j-r_k}\in\mathbb Z
```

is at most $`K N^{o(1)}`$. Pairs involving $`r_j=b`$ or $`r_k=b`$ cost at most $`2K`$, so omit them. Put

```math
z_j=\frac1{r_j-b}=\frac{A_j}{B'_j}
```

in lowest terms with $`B'_j>0`$. The condition implies that

```math
x=\frac{|A_j B'_k-A_k B'_j|}
{\gcd(A_j,A_k)\gcd(B'_j,B'_k)}
```

divides $`|n|`$. Indeed this is the absolute denominator of $`z_j/(z_j-z_k)`$, the indicated ratio. Interchange the two indices if necessary to have $`B'_j\ge B'_k`$, since $`x`$ is symmetric.

For fixed $`j`$ there are at most $`N^{o(1)}`$ choices for $`x`$ and the two gcd factors by the divisor bound applied to $`|n|,|A_j|,B'_j`$. Choose also the sign of the determinant. Now $`A_j B'_k-A_k B'_j`$ is fixed. Since $`A_j`$ is a unit modulo $`B'_j`$, this determines $`B'_k`$ modulo $`B'_j`$, hence exactly by $`1\le B'_k\le B'_j`$, and then determines $`A_k`$. This proves the counting fact.

First assume (1) with distinct $`r_i`$. Apply this fact to frequency triples from three distinct groups $`i,j,k`$ in their respective retained Fourier ranges. Suppose

```math
n+m+\ell=0,\qquad n m\ell\ne0.
```

For each triple of this kind

```math
D=n r_i+m r_j+\ell r_k
  =n(r_i-\theta)+m(r_j-\theta)+\ell(r_k-\theta)
```

has absolute value at most $`N^{o(1)}`$ by (1) at the maximal speeds. Its denominator is at most $`N^{o(1)}`$ by the frequency order bounds. Hence $`D`$ has at most $`N^{o(1)}`$ possibilities over **all** such triples. Fix $`i,n,D`$ and take $`b=r_i-D/n`$ in the preceding fact. All required differences have polynomial size numerators and denominators by (1), and

```math
m=-n\,\frac{b-r_k}{r_j-r_k}.
```

Thus for any fixed $`(i,n)`$ there are at most $`K N^{o(1)}`$ possible tuples $`(j,m,k,\ell)`$, since $`m`$ and $`\ell`$ are determined once $`j,k,D`$ are fixed. This bound is symmetric in the three positions.

If we assume only (2), each $`(i,n)`$ admits at most $`K^2 N^{o(1)}`$ such tuples. Indeed choose $`j,k`$ and count the $`m`$ from the two congruences $`s_j\mid m q_j`$, $`s_k\mid(n+m)q_k`$ for some $`q_j,q_k\le N^{o(1)}`$, using the spacing argument of [the mixed estimate](pruning.md#1-a-mixed-estimate). Both frequency bounds cut $`m`$ to an interval of length at most $`N^{1+o(1)}\min(B_j,B_k)`$, so there are at most $`N^{o(1)}`$ possibilities per pair of indices.

In the third alternative write $`P,Q`$ for a pair of different families, with $`K_P,K_Q`$ groups respectively. For triples in one family use the first bound. For mixed triples order the indices as $`i\in Q`$ and $`j,k\in P`$. At fixed $`(i,n)`$ write

```math
D=n(r_i-\theta_P)+m(r_j-\theta_P)+\ell(r_k-\theta_P).
```

This lies in an interval of length $`N^{o(1)}`$ about the fixed first term. The denominator of $`D=n r_i+m r_j+\ell r_k`$ is again at most $`N^{o(1)}`$, so there are at most $`N^{o(1)}`$ possibilities, regardless of the size of the first term. At each one use $`b=r_i-D/n`$ and the reciprocal counting fact on family $`P`$. Indeed $`b`$ has polynomial denominator and differs by at most $`N^{o(1)}`$ from $`\theta_P`$, so all required differences have polynomial size numerators and denominators. This gives degree at most $`K_P N^{o(1)}`$ at fixed $`(i,n)`$. At fixed $`(j,m)`$ use the spacing argument from the second alternative, giving degree at most $`K_P K_Q N^{o(1)}`$.

In all three alternatives bound the coefficient on $`\ell`$ by $`N^{-1+o(1)}`$ and apply Cauchy over the allowed tuples on the other two coefficients. This costs the geometric mean of the two degree bounds. For mixed triples the coefficient chosen on $`\ell`$ belongs to either of the two positions in the repeated family. Thus, writing

```math
H=\begin{cases}
  K &\text{in the first case},\\
  K^2 &\text{in the second case},\\
  K+\max(K_1\sqrt{K_2},K_2\sqrt{K_1}) &\text{in the third case},
\end{cases}
```

we get by (6) that the total absolute contribution of triples with all frequencies nonzero is at most

```math
H N^{-1+o(1)}\sum_i\|X_i^+\|_2^2\le H N^{-1+o(1)}=o(1).
```

If exactly one frequency is zero, the two nonzero frequencies are opposite. For any two distinct groups there are at most $`N^{o(1)}`$ such common frequencies, by (2) and the order restrictions. To see this, each common frequency $`n`$ satisfies $`\operatorname{lcm}(s_i,s_j)\mid n q_i q_j`$ for some $`q_i,q_j\le N^{o(1)}`$, and $`|n|\le N^{1+o(1)}\min(B_i,B_j)`$. Summing the two small coefficient bounds over pairs and using the bounded total of the means gives $`O(K^2 N^{-2+o(1)})=o(1)`$. The uniform truncation errors are negligible by (6).

It follows by nonnegativity and (6) that

```math
\int\sum_{i,j,k\ \mathrm{distinct}} X_i X_j X_k\le \mu^3+o(1). \tag{7}
```

This bound implies that $`X^2`$ is uniformly integrable along the sequence. Indeed at $`X>T`$ with $`T\ge8`$, if a group contributes at least $`X/4`$ then $`X^2\le32\sum_i X_i(X_i-1)`$. Otherwise the distinct-group triple sum is at least $`X(X-X/4)(X-X/2)`$. Hence

```math
\int_{X>T} X^2\ll 1/T+o(1)
```

by (4) and (7).

Put $`Y=\sum_i\mathbf1_{X_i>0}`$. By (4), $`X=Y`$ outside a set of measure $`o(1)`$. Uniform integrability, (5) and (7) give

```math
\int Y=\mu+o(1),\qquad
\int Y(Y-1)=\mu^2+o(1),\qquad
\int Y(Y-1)(Y-2)\le\mu^3+o(1).
```

Since $`Y`$ is nonnegative integer valued and almost always positive, the polynomial $`P(y)=(1-y)(y-3)(y-4)`$ has

```math
o(1)\ge\int P(Y)
  \ge 12-12\mu+5\mu^2-\mu^3-o(1)
  =(2-\mu)(\mu^2-3\mu+6)-o(1).
```

Therefore $`\mu\to2`$ and $`Y`$ lies in $`\{1,3,4\}`$ outside a set of measure $`o(1)`$. The first two moments force the middle value to have probability tending to zero. Indeed $`\int (Y-1)(Y-4)\to0`$ and $`Y^2`$ is uniformly integrable. We have proved

```math
\Pr(X\notin\{1,4\})=o(1). \tag{8}
```

However the total mean tends to two, and the retained masks are nonincreasing under divisibility of the gcd. Deleting speeds and keeping their former competitors' masks unchanged preserves this property and the bound of one retained interval per center. Thus [the consecutive-count estimate](../uniform-turnover/weighted.md#5-two-consecutive-counts) gives two consecutive values of $`X`$ with probabilities bounded below. This contradicts (8).
