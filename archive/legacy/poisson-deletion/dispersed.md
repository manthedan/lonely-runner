# Dispersed valuations give a conditional Poisson law

[Main results and proof index](README.md)

## 1. A calculation on a circle of fixed length

Use $`t`$ uniform modulo a fixed positive integer $`M`$. At each speed $`v`$ of a list $`D`$ of at most $`N`$ distinct positive integers use intervals and zero-one coefficients as in [Projection with residues §1](../residue-variance/README.md#1-conditional-first-moments). Thus the count is

```math
X(t)=\sum_{v\in D}\sum_{n\in\mathbb Z} c_v(n)
1_{\{N(vt-n)\in I_{v,n}\}},\qquad m=\mathbb E X.
```

The decision and the interval $`I_{v,n}\subseteq[-R,R]`$ may use $`v`$, $`\gcd(n,v)`$ and $`n/\gcd(n,v)\bmod M`$. At any center $`n/v`$ at most one speed is admitted. The constant $`R`$ is fixed. All statements here also hold for boundedly many disjoint intervals per numerator, within the same enclosing range, allowing implied constants to depend on the bound on their number.

Take any prime $`p`$ and write $`h(v)=\nu_p(v)`$. For nonempty $`D`$ put

```math
\delta=\frac1N\max_{j\ge0}|\{v\in D:h(v)=j\}|. \tag{1}
```

**Lemma.** For every integer $`a\ge\max_{D} h`$,

```math
\mathbb E\,d_{\mathrm{TV}}
\big(\mathcal L(X\mid p^a t\bmod M),\operatorname{Pois}(m)\big)
  \ll_{R,M} \delta\big(1+\log_p(1/\delta)\big). \tag{2}
```

The estimate is uniform in $`p,a`$ and the size of the speeds. In contrast with the [conditional law at a rational scale](../poisson-rows/README.md), one prime suffices for all the groups. No extra valuation gap is required above the list. An empty list gives the zero error directly.

## 2. Short ranges of valuations

We can assume $`N>2R`$ and $`\delta<1/2`$, since $`\delta\ge1/N`$ and the distance is at most one. Put

```math
b=\left\lceil 12\log_p(1/\delta)\right\rceil.
```

Delete the labels with $`h(v)>a-b`$. Their number is at most $`b\delta N`$. Keep all masks unchanged. This costs $`O_R(b\delta)`$ in expected conditional total variation and the same in changing the Poisson mean. For the first estimate couple at the same time and use the raw interval bound. For the second add an independent Poisson variable of mean equal to the change.

Partition the remaining labels by increasing valuation into blocks $`D_i`$ of size at most $`2\delta N`$, without splitting levels. Close a block whenever it reaches $`\delta N`$. Thus there are at most $`1+1/\delta`$ blocks. Put $`u_i=|D_i|/N`$, $`X_i`$ for the count on $`D_i`$ and $`m_i=\mathbb E X_i\le 2R u_i`$.

Write $`c_i=b+\max_{D_i} h\le a`$. By the [conditional first moment](../residue-variance/README.md#1-conditional-first-moments) with exponent $`1/4`$, using the projected weight bound $`w\le M p^{-b}`$,

```math
\|\mathbb E[X_i\mid p^{c_i}t\bmod M]-m_i\|_1
  \ll_{R,M}p^{-b/4}\le\delta^3. \tag{3}
```

Of the labels in later blocks call those with $`h(v)<c_i+b`$ the neighbors of $`D_i`$, and all others distant. Write $`Y_i,T_i`$ for their counts respectively. The neighbors occupy fewer than $`2b`$ levels so they number at most $`2b\delta N`$. The [distinct-center pair estimate](../poisson-rows/README.md#3-projection-estimates) gives

```math
\mathbb E(X_i)_2\ll_R u_i^2,\qquad
\mathbb E X_i Y_i\ll_R u_i b\delta. \tag{4}
```

Here $`(x)_2=x(x-1)`$. One can use raw labels $`Mv`$ on the unit circle, since the count never includes two hits at one center.

For any shift $`\sigma=M l/p^{c_i}`$ with $`l`$ integral,

```math
\mathbb E|T_i(t+\sigma)-T_i(t)|\ll_R p^{-b}. \tag{5}
```

Indeed for each distant label $`v`$ the numerator changes by the integer $`v\sigma`$ with identical scaled error. If $`p^{h(v)-c_i}\nmid n`$, the gcd $`g=(n,v)`$ stays unchanged. Moreover $`g\mid v/p^{c_i}`$, so the primitive numerator is unchanged modulo $`M`$. On all other numerators count the enclosing raw hit, with mean cost at most $`2R/(Np^b)`$ per label. This proves (5).

## 3. Comparing with independent variables

Put $`O=p^a t\bmod M`$. Test the pair consisting of the total count and $`O`$ against any measurable function bounded by one. Replace the block counts by independent Poisson variables of means $`m_i`$, in increasing order, independent also of the time. At step $`i`$ average out the variables already replaced, so that the test has the form $`f(X_i+Y_i+T_i,O)`$.

Write $`D f(x,O)=f(x+1,O)-f(x,O)`$. For any integer $`n\ge0`$,

```math
f(x+n,O)=f(x,O)+1_{\{n>0\}}D f(x,O)+E,\qquad |E|\le(n)_2.
```

Since $`|m_i-\Pr(X_i>0)|\le\mathbb E(X_i)_2/2`$ and the analogous Poisson bound holds, the replacement costs at most $`O_R(u_i^2)`$ plus

```math
\left|\mathbb E[(1_{\{X_i>0\}}-m_i)\, D f(Y_i+T_i,O)]\right|.
```

Replace $`Y_i`$ by zero here at cost $`O_R(u_i b\delta)`$ by (4) and $`\mathbb E Y_i\ll_R b\delta`$. This is where using a difference of the test removes the need to discard neighbors between successive blocks.

Now replace $`D f(T_i,O)`$ by its average over the shifts of (5). The cost is $`O_R(p^{-b})`$ because the indicator is bounded, the shifted counts are integral and $`O`$ stays fixed. The averaged difference has absolute value at most two and is measurable in $`p^{c_i}t\bmod M`$. Replace the indicator by $`X_i`$ at cost $`O_R(u_i^2)`$ by (4). The remaining expectation is $`O_{R,M}(\delta^3)`$ by (3).

Thus the total cost over all blocks is $`O_{R,M}(b\delta)`$, since $`\sum_i u_i\le1`$, $`\max u_i\le2\delta`$ and there are at most $`1+1/\delta`$ blocks. The joint total variation against the product with the Poisson law is the expected conditional distance, as is seen by summing the absolute differences at every count and then averaging over $`O`$. This proves (2).

## 4. Marked processes

Use a positive speed scale $`B=B_N`$ on lists $`D,U`$ with $`|D\cup U|\le N`$. Assume $`\delta\to0`$ in (1), and when both lists are nonempty let

```math
\min_{v\in U} h(v)-\max_{v\in D} h(v)\to\infty.
```

Use the [joint return processes](../poisson-separation/arithmetic.md#1-joint-limits) observed on compact speed ranges in $`v/B\in(0,\infty)`$, using any fixed finite colors of the labels. Additional deterministic label marks may be included, using finite partitions with limiting null boundaries. All ingredients for subsequential convergence and the convergence of finite-window cluster counts are given in that reference. In particular the expected number of distinct pairs of centers with times a distance at most $`\delta`$ apart in a fixed real and mark window is $`O(\delta)`$ for small $`\delta`$, uniformly as $`N`$ tends to infinity. The constants in this statement may depend on the window.

**Process consequence.** In every joint limit the process on $`D`$ is Poisson on times and cluster marks, and independent of the process on $`U`$. If $`U`$ is empty the Poisson conclusion still holds.

Indeed fix a finite window with level $`d`$, so that after reduction the time variable $`T`$ is uniform modulo $`M=d^2`$ and the points have coordinates

```math
s=(NB/d)(T-n/v),\qquad x=v/B,\qquad d a_v\equiv-n\pmod{d^2}
```

so $`N(vT-n)=d x s`$ in the process time coordinate.

Take finitely many disjoint cells defined using a bounded time partition and finite tests of cluster marks on $`D`$. Require a nonempty observed mark. For any subunion its count is of the form in §1. Assign each center to its least $`D`$ label in the speed window and use [the reduced-numerator reading](../poisson-separation/arithmetic.md#2-poisson-law-of-the-higher-process) of every other root there. A bounded time test gives finitely many intervals for the scaled error in the displayed identity.

If $`U`$ is nonempty take $`a=\min_{v\in U}h(v)`$. All observations on $`U`$ at the chosen level are measurable in $`p^a T\bmod M`$, since translating $`T`$ by $`M/p^a`$ translates every observed numerator at speed $`w\in U`$ by the multiple $`Mw/p^a`$ of $`M`$. This leaves all real coordinates unchanged. When $`U`$ is empty increase $`a`$ freely. By (2) every subunion therefore has Poisson void probability in the limit even against arbitrary finite tests of the $`U`$ observations. Its mean passes to the limiting cluster intensity. Inclusion-exclusion gives the law of the occupied cells jointly with those observations. Refine the time partition so that the sums of occupied-cell indicators tend to counts, using local finiteness and distinct cluster times. This gives independent Poisson counts in the original cells, independent as a vector of the tested observations. Increasing $`d`$ through a divisibility exhaustion, refining the finite readings and exhausting the compact speed and time ranges gives the assertion. On the finite windows the grouped marks converge as just recalled, so these are statements about the complete clusters, including coincident roots in different label colors.
