# A large common numerator factor

[Main results and proof index](README.md)

Use [the notation for the separated pairs](orders.md), with $`\gamma=\gcd(b)>0`$ and the original winner indicators $`I_v`$ at radius $`1/(qN)`$. Put

```math
b'=b/\gamma,\qquad C_v=v/\gcd(v,\gamma).
```

Here $`C_v`$ is the numerator of $`v/\gamma`$ in lowest terms. In this chapter assume only $`C_v\le N^D`$ for fixed $`D\ge1`$. The horizontal basis satisfies $`\|B\|\to0`$ and the given absence of bounded relations. No rate of shrinking is needed.

For every fixed $`\eta>0`$,

```math
\lim_{q\to\infty}\limsup_{N\to\infty}
q^2\mathbb E\!\left[J\sum_{\substack{v,w\in V,\ v\ne w\\
  \gcd(C_v,C_w)\ge N^\eta}} I_v I_w\right]=0.
\tag{1}
```

We do not need sparsity here. In particular (1) concerns large prime powers as well as products of smaller ones.

## 1. Projecting the witness

For the fixed window size $`R\ge1`$ let

```math
\mathcal J=\{j\in\mathbb Z^d:0<\|Bj\|\le R\}.
```

This has $`O_{R,d}(N)`$ points, and the $`bj`$ are nonzero and distinct on it for large $`N`$ by absence of bounded relations. For every prime power $`p^k`$,

```math
\#\{j\in\mathcal J:p^k\mid b'j\}
  \ll_{R,d} N(p^{-k}+\|B\|). \tag{2}
```

Indeed choose a coordinate with coefficient prime to $`p`$. On every line parallel to that coordinate the condition specifies one residue modulo $`p^k`$. Add the origin to the window so that the integers on each line form a single interval. The number of lines meeting this enlarged finite set is $`O_{R,d}(N\|B\|)`$. To see this, count the terminal points in the positive coordinate direction. They satisfy $`R-\|B\|<\|Bj\|\le R`$ and their translates of the fundamental cell $`B[0,1)^d`$ have disjoint interiors, volume $`1/N`$ and union in a shell of thickness $`O_d(\|B\|)`$. The whole ball enlarged by the cell diameter gives the original cardinality bound. This proves (2) uniformly.

Form the list of distinct positive speeds $`|bj|`$ for $`j\in\mathcal J`$, electing the least speed at each center within this list. Let $`X`$ count the elected intervals at phase radius $`R/(qN)`$. The event $`J`$ has indicator bounded by $`X`$, since a nonzero point with $`j=0`$ would have vertical coordinate of absolute value at least $`N`$. We have $`\mathbb E X\ll_{R,d}1/q`$.

For $`p`$ prime, $`a\ge1`$, put

```math
s=p^{a+\nu_p(\gamma)}.
```

Write $`P_s`$ for averaging over the shifts by $`i/s`$ as in the separated-pair estimate. Then

```math
\|P_s X-\mathbb E X\|_2
  \ll_{R,d} p^{-a/8}+\|B\|^{1/2}. \tag{3}
```

To prove this, split the list at $`p^{\lceil a/2\rceil}\mid b'j`$, retaining the same election in both parts. On the part with this divisibility, (2) gives normalized cardinality $`O_{R,d}(p^{-a/2}+\|B\|)`$. The second moment of this count is at most a constant times the normalized cardinality by the diagonal and the distinct-center estimate. Use $`L^2`$ contraction for this part. On the other part each order $`s/\gcd(s,bj)`$ is a multiple of $`p^{\lceil a/2\rceil}`$. Apply [the combined projection estimate](../wide-grids/projection.md#2-the-combined-estimate) with exponent $`1/2`$ and the frequency cutoff tending to infinity. Its projected weight bound is at most $`p^{-a/2}`$ by (2) there, and its retained mass is $`O_{R,d}(1)`$. This proves (3) by the triangle inequality.

## 2. Clipping after a fresh election

Use the sublist $`U=\{v:p^a\mid C_v\}`$ and put $`\delta_{p,a}=|U|/N`$. It consists of multiples of $`s`$. Re-elect on $`U`$ alone and let $`H`$ count these new hits at radius $`1/(qN)`$. Every original winner in $`U`$ remains a winner, and $`H`$ is invariant under the shifts by $`i/s`$. By [the distinct-center bound](../progressions/coincidence.md),

```math
\mathbb E(H)_2\le4\delta_{p,a}^2/q^2,
```

where $`(H)_2=H(H-1)`$. With $`A=\sum_{v\in V}I_v`$ and any fixed positive integer $`K`$, put $`G=\min((H)_2,K^2)`$. We have $`\|G\|_2\le 2K\delta_{p,a}/q`$. Thus

```math
\begin{aligned}
  \mathbb E\!\left[J\,1_{\{A\le K\}}
    \sum_{v,w\in U,\ v\ne w}I_v I_w\right]
  &\le\mathbb E[XG]=\mathbb E[(P_s X)G]\\
  &\ll_{R,d} \delta_{p,a}^2/q^3
    +\frac{K\delta_{p,a}}q
    (p^{-a/8}+\|B\|^{1/2}).
\end{aligned} \tag{4}
```

In particular the cost of the projection error has a full factor of the sublist density.

For any fixed $`T>1`$, the sum of $`\log p/\log N`$ over powers $`p^a>T`$ dividing $`\gcd(C_v,C_w)`$ on a pair in (1) is at least $`\eta/2`$ for large $`N`$. Indeed the contribution of the finitely many smaller powers tends to zero. Also

```math
\sum_{p,a} \frac{\log p}{\log N}\delta_{p,a}
  =\frac1N\sum_{v\in V}\frac{\log C_v}{\log N}
  \le D.
```

Sum (4) over these large powers with the indicated weights. Taking $`N\to\infty`$ and then $`T\to\infty`$ gives the upper bound $`O_{R,d,D,\eta}(q^{-3})`$ for the restricted expectation, independent of $`K`$. At fixed $`q`$ the [uniform integrability of the squared count](../cluster-pairs/README.md#1-the-theorems) now permits $`K\to\infty`$. Multiply by $`q^2`$ and let $`q\to\infty`$ to obtain (1).
