# Restricted frequencies on sets of arcs

[Main results and proof index](README.md)

Write $`e(t)=\exp(2\pi i t)`$ and use $`s,\varpi`$ of [the test](pencil.md#1-the-conditions) and [the harmonic requirement](README.md#1-the-harmonic-requirement). Use a cutoff $`B_N\to\infty`$ of subpower size. This extends [the smooth projection calculation](../raw-relations/consequences.md#3-against-one-untruncated-count) to a bounded number of intervals at arbitrary locations.

## 1. A scaled character sum

Let $`R=N^{1+o(1)}`$ with $`R\le N`$. On every fixed compact interval the measures

```math
\nu_R=\frac1R\sum_{k\ \text{passing}}\delta_{k/R}
```

converge weakly to $`s\,dr`$. Indeed each omitted positive integer up to $`C R`$ has exactly one prime factor above $`N^\varpi=R^{\varpi+o(1)}`$, since $`\varpi>1/2`$. Sum the counts of multiples over those primes. After division by $`R`$, the error from the floors is $`O_C(1/\log R)`$ by the prime number theorem, and the sum of the reciprocals of the primes is $`-\log\varpi+o(1)`$ by Mertens' theorem. This treats any subinterval and the negative integers follow by symmetry.

If $`\alpha=\alpha_N`$ is real with $`R\|\alpha\|\to\infty`$, then on the same compact interval

```math
e(R\alpha r)\,\nu_R(dr)\longrightarrow0 \tag{5}
```

weakly against continuous functions. In fact the phases in the sum are $`e(k\alpha)`$ and the corresponding unrestricted sum over any interval is $`O(1/\|\alpha\|)=o(R)`$ by a geometric series.

It remains to bound the omitted sums on subintervals of $`[-C,C]`$. Fix $`0<\epsilon<(1-\varpi)/3`$. Omissions at primes $`p>R^{1-2\epsilon}`$ cost $`O_C(\epsilon R)+o(R)`$ before normalization by Mertens' theorem. For the remaining omitted primes

```math
N^\varpi<p\le R^{1-2\epsilon}
```

we can sum the geometric bound $`O_C(\min(R/p,1/\|p\alpha\|))`$, with $`1/0=\infty`$. Use Dirichlet approximation to take a reduced fraction $`a/q`$ with

```math
1\le q\le R^{1-\epsilon},\qquad
|\alpha-a/q|\le\frac{2}{qR^{1-\epsilon}}.
```

Thus $`p|\alpha-a/q|\le2R^{-\epsilon}/q`$.

* When $`q=1`$ we have $`\|p\alpha\|=p\|\alpha\|`$ eventually. The sum is $`O_C(1/\|\alpha\|)=o(R)`$ since the reciprocals of these primes have bounded sum.
* When $`1<q\le R^\epsilon`$, every such prime exceeds $`q`$, so $`\|p\alpha\|\ge1/(2q)`$. The sum is $`O_C(q R^{1-2\epsilon})=o(R)`$.
* When $`q>R^\epsilon`$, consider one dyadic range $`P<p\le 2P`$. Over a block of $`q`$ consecutive integers the residues $`p a\bmod q`$ run through all classes when we include the composite integers too. A zero residue costs $`O_C(R/P)`$ and the other residues together cost $`O_C(q\log q)`$, by comparison with $`\|p a/q\|`$ for each actual prime. Thus the cost on this range is

```math
O_C((1+P/q)(R/P+q\log q)).
```

This sums to $`o(R)`$ over all the ranges by $`R^\epsilon<q\le R^{1-\epsilon}`$ and the bounds on $`p`$.

Let $`\epsilon`$ tend to zero and approximate continuous functions by step functions to prove (5).

## 2. Separated sets of arcs

Take three pairwise disjoint sets $`E_i\subset\mathbb R/\mathbb Z`$, each a union of a bounded number of intervals, each of measure $`O(1/R)`$. Write $`f_i=\mathbf1_{E_i}`$ and

```math
W_i(t)=\sum_{\substack{k\ \mathrm{passing}\\ |k|\le B_N N}}
\widehat f_i(k)e(kt).
```

These sums are real. We claim

```math
\begin{aligned}
  R\int_0^1 W_i W_j\,dt&=s R\,\delta_{ij}|E_i|+o(1),\\
  R\int_0^1 f_j |W_i-s f_i|^2\,dt&=o(1).
\end{aligned} \tag{6}
```

The errors are uniform for fixed bounds on the numbers of intervals and on $`R|E_i|`$, and any prescribed uniform $`o(1)`$ tolerance in the exponent of $`R`$.

Pass to subsequences so the numbers of component intervals are fixed and the distance between each pair of their left endpoints, multiplied by $`R`$, has a limit in $`[0,\infty]`$. Group together the intervals for which this limit is finite. The grouping is consistent by the triangle inequality. For each group $`g`$ take one of its endpoints as origin $`\theta_g`$ and use coordinates $`u=R(t-\theta_g)`$ with a bounded lift on all the intervals of the group. Along a further subsequence take limits of all these bounded endpoints. The part of $`f_i`$ in group $`g`$ has in these coordinates an indicator $`f_{ig}^*`$ supported in a fixed bounded interval and converging in $`L^1`$ and $`L^2`$ on the line. Write $`F_{ig}`$ for its line Fourier transform. These transforms converge uniformly and

```math
\widehat f_i(k)=\frac1R\sum_g
e(-k\theta_g) F_{ig}(k/R).
```

For fixed large $`C`$, first cut the sums $`W_i`$ at $`|k|\le C R`$, which lies within the given cutoff eventually. Parseval and §1 give the first expression in (6) with this cutoff as

```math
s\sum_g\int_{-C}^C F_{ig}\overline{F_{jg}}\,dr+o(1).
```

Indeed all cross terms between distinct groups vanish by (5) with $`\alpha=\theta_{g'}-\theta_g`$. For the same reason the value of the truncated $`W_i(\theta_g+u/R)`$ is

```math
s\int_{-C}^C F_{ig}(r)e(ru)\,dr+o(1),
```

uniformly on bounded $`u`$ by equicontinuity and bounded mass on the compact frequency interval.

The squared $`L^2`$ norm of the omitted part of $`W_i`$, using measure $`R\,dt`$, is $`O(1/C)`$ by orthogonality and $`|\widehat f_i(k)|\ll1/|k|`$. Each $`F_{ig}`$ has the same tail estimate for line measure by the bounded number of intervals. Sending $`C`$ to infinity and using Plancherel and $`L^2`$ Fourier inversion proves both parts of (6) on this subsequence, since $`\sum_g\int f_{ig}^* f_{jg}^*\,du=R\,\delta_{ij}|E_i|`$. The same argument applies starting from any sequences satisfying the bounds, proving uniformity.

Also, orthogonality gives

```math
\int_0^1 W_i f_j\,dt=\int_0^1 W_i W_j\,dt.
```

This remains exact for sums using any common symmetric subset of the selected harmonics at that label.
