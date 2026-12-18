# Local coverage near rational times

[Main results and proof index](README.md)

[Statement](README.md#1-the-shifted-test)

## 1. Shrinking intervals

Suppose $`q=q_N\ge1`$ is an integer with $`q=o(N)`$. Take a fixed compact interval $`K\subset(1,\infty)`$. Under the hypotheses of the shifted test,

```math
\lim_{T\to\infty}\limsup_N\frac1q
\sum_{\substack{a\bmod q\\(a,q)=1}}\int_K
1_{\{\|k(a/q+x/(qN))\|>1/N\ \text{for all }k\in A_N\cap[1,TN]\}}\,dx
  =0. \tag{1}
```

The negative interval $`-K`$ works too by reflection. The weighting is $`1/q`$. In particular for every fixed reduced fraction the conclusion holds individually, including near zero on the scale $`x/N`$.

To see this, use $`u_N=q`$ in [the shifted test](README.md#1-the-shifted-test). For a reduced fraction $`a/q`$ partition $`K`$ according to

```math
x=\frac{N}{j-qt},\qquad aj\equiv-1\bmod q,\qquad 0\le t<1.
```

Indeed the intervals for $`j-qt`$ tile the positive range up to endpoints, and $`s=j/N`$ stays in a fixed compact subinterval of $`(0,1)`$ for large $`N`$. Each $`j`$ occurs for only one reduced residue $`a`$. Moreover $`dx/dt=q x^2/N`$.

For $`k=mj+nq`$ the identity

```math
k\left(\frac aq+\frac{x}{qN}\right)
  = m\frac{aj+1}q+na+\frac{mt+n}{j-qt}
```

gives a hit when $`|mt+n|\le s-qt/N`$. Changing the right side from $`s`$ to $`s-qt/N`$ costs $`O_T(q/N)`$ in $`t`$-measure at each $`j`$ for all the tests with $`m\le T`$ together. Also $`k\le TN`$ for these tests for all sufficiently large $`N`$ since $`s`$ stays bounded away from one and $`|n|\le T+1`$. Thus (1) follows by the Jacobian and (2) of the statement.

If [the first moment bound](README.md#2-control-of-exceptional-times) holds with $`\lambda=1`$, one can replace the measure of failure on $`K`$ in (1) by the proportion of failed cells, on the scale $`1/N`$ for the sum over $`j`$ from all reduced residues. Here a cell fails if **any** of its points in $`K`$ fails. Indeed for fixed $`T`$ there are only finitely many threshold values for full coverage in $`s`$. Discard all $`j/N`$ within $`q/N`$ of these thresholds at total cost $`O_T((q+1)/N)`$. Every remaining pattern successful for every $`t`$ at $`s`$ is still successful for every $`t`$ at $`s-q/N`$.

## 2. Removing repeated centers

Fix $`q\ge1`$ and a unit class $`r\bmod q`$, using its representative $`0\le r<q`$. For $`m\ge1`$ take just the labels $`k\in A_N`$ satisfying

```math
k\equiv mr\bmod q,\quad
g=\gcd\left(m,\frac{k-mr}q\right),\qquad
  \frac{bk}{g}\notin A_N\quad(1\le b<g). \tag{2}
```

Here $`g\mid k`$. After extraction for all choices take their horizontal densities $`F_{m,q,r}`$ normalized by

```math
\frac qN\sum_{k\text{ in }(2)}\delta_{k/N}
  \longrightarrow F_{m,q,r}(x)\,dx
```

on compact intervals. Thus $`0\le F_{m,q,r}\le1`$. For almost every $`0<s<1`$, simultaneously for all $`q,r`$,

```math
2s\sum_{m\ge1} F_{m,q,r}(ms)\ge1. \tag{3}
```

In particular, for $`q=1`$ this uses only those $`k`$ that win among selected multiples of $`k/\gcd(k,m)`$. Dropping the last condition in (2) gives the weaker test with ordinary individual densities in the classes $`mr\bmod q`$, and for $`q=1`$ the usual density of all labels.

For the proof use $`u_N=q`$, $`j\equiv r\bmod q`$. A successful test with indices $`m,n`$ can be replaced by the shortest selected pair on that rational line, still successful, with no increase of $`m`$. Indeed for $`k=mj+nq`$ the number $`g`$ in (2) equals $`\gcd(m,n)`$, and $`(bm/g,bn/g)`$ reduces $`|mt+n|`$ by the factor $`b/g`$.

Integrate the number of successful tests through $`T`$ restricted by (2), over $`t\in[0,1]`$ and over $`j`$ in the indicated class, weighting by $`(q/N)\psi(j/N)`$ for a nonnegative continuous $`\psi`$ supported compactly in $`(0,1)`$. Its lower limit as $`N\to\infty`$ and then $`T\to\infty`$ is at least $`\int\psi`$ by [the shifted test](README.md#1-the-shifted-test). For each fixed $`m`$ the $`t`$-length for $`n=0,-m`$ is $`s/m`$ each, for $`-m<n<0`$ it is $`2s/m`$, and otherwise zero. As $`j`$ runs in its class, the values $`k=mj+nq`$ for $`-m<n\le0`$ cover each class $`k\equiv mr\bmod q`$ once, since these $`n`$ give a full system modulo $`m`$. The two endpoint half weights combine since $`j/N`$ differs from $`k/(mN)`$ by $`O_m(q/N)`$, and the condition (2) is the same at both endpoints. Thus the contribution of $`m`$ tends to

```math
\int_0^1 2s\,\psi(s)F_{m,q,r}(ms)\,ds.
```

Sum over $`m`$, then use monotone convergence and arbitrary $`\psi`$ to prove (3). The sum is locally integrable, for $`F_{m,q,r}\le q\int f(\,\cdot\,,J)\,dJ`$ and $`\sum_{m\asymp x}1/m=O(1)`$ on each fixed multiplicative range.
