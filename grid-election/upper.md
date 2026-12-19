# Upper bounds for the changes on a grid

[Statement and proof index](README.md)

We first reduce to a bound at one deleted speed. All estimates treat an arbitrary observing subset $`S`$ and arbitrary additional competitors.

## 1. Charging the old winners

For a deleted speed $`w`$ write

```math
w/g=b/q,\qquad (b,q)=1,\qquad q=q_w.
```

Then $`q\mid g`$ and $`w=(g/q)b`$. If a center $`n/w`$ is newly won by $`v=ga\in S`$, its old winner $`w`$ is smaller than $`v`$. Hence $`b<CNq`$. At this center $`b\mid na`$, so

```math
\frac wv=\frac b{q a}\le \min(1,(n,b)/q).
```

This bounds the ratio of the new and old interval lengths. There is at most one new winner at each center. Averaging over all $`w`$ numerators, including those at which $`w`$ did not win, gives

```math
\Delta\le\frac2N\sum_{\substack{w\in W\\b<CNq}}D_q(b),\qquad
D_q(b)=\frac1b\sum_{n\bmod b}\min(1,(n,b)/q). \tag{4}
```

The average reduces modulo $`b`$ because $`b\mid w`$. For each $`q`$ the integers $`b`$ in the sum are distinct. Write $`n_q`$ for their count. Thus $`\sum n_q\le N`$ and $`n_q\le N/B`$ for $`q<B`$.

## 2. A small moment of the numerator gcd

Let $`0<\epsilon<1`$ be fixed, and take $`0<\sigma\le1-\epsilon`$. Then

```math
D_q(b)\le q^{-\sigma}G_\sigma(b),\qquad
G_\sigma(b)=\frac1b\sum_{n\bmod b}(n,b)^\sigma.
```

Independence at distinct primes gives

```math
\begin{aligned}
  G_\sigma(b)
  &=\prod_{p^a\Vert b}\left(1+\sum_{j=1}^a
    \frac{p^{j\sigma}-p^{(j-1)\sigma}}{p^j}\right)\\
  &\le\prod_{p\mid b}\left(1+\frac{p^\sigma-1}{p-p^\sigma}\right).
\end{aligned} \tag{5}
```

Consider $`T\ge e^2`$. Primes $`p\le T`$ contribute at most $`O_\epsilon(\sigma T^\sigma\log T)`$ to the logarithm, since $`p^\sigma-1\le\sigma T^\sigma\log p`$ and $`\sum_{p\le T}(\log p)/p\le 2\log T`$. The last estimate follows by counting multiples of each prime in $`\lfloor T\rfloor!`$.

The larger primes contribute at most a constant depending only on $`\epsilon`$ times

```math
J(b)=\sum_{\substack{p\mid b\\p>T}}p^{\sigma-1}.
```

For every $`X\ge1`$ we have

```math
\sum_{b\le X}\exp(T^{1-\sigma}J(b))
  \le X\prod_{p>T}\left(1+\frac{\exp((T/p)^{1-\sigma})-1}{p}\right)
  \ll_\epsilon X.
```

Indeed expand the product of the nonnegative increments at the primes, then use that multiples of $`d`$ number at most $`X/d`$. The logarithm of the product is $`O(T^{1-\sigma}\sum_{n>T}n^{-2+\sigma})=O_\epsilon(1)`$. Thus outside at most $`O_\epsilon(X e^{-2T})`$ integers $`b\le X`$ we have $`J(b)\le 2T^\sigma`$ and

```math
D_q(b)\le q^{-\sigma}
\exp\big(K_\epsilon(1+\sigma\log T)T^\sigma\big) \tag{6}
```

with a constant $`K_\epsilon`$ independent of $`T,\sigma,X,q`$.

## 3. The general logarithmic rate

For each $`q`$ put $`Q=\max(q,B)`$ and

```math
T=e^2+\log(CQ^3),\qquad R_Q=\frac{\log Q}{\log T}.
```

Use (6) with $`X=CNq`$. The number of exceptional labels summed over $`q`$ is at most

```math
O_\epsilon\left(\sum_{q\ge1}\frac{Nq}{C\max(q,B)^6}\right)
  =O_\epsilon(N B^{-4}).
```

Their contribution is negligible by (4). Here and below the parameter $`\sigma`$ may depend on $`Q`$.

The function $`R_Q`$ increases with $`Q`$, since $`\log T>3\log Q/T`$. In the range $`R=R_B\to\infty`$ take

```math
\sigma=(1-\epsilon)\frac{\log R_Q}{\log T}.
```

This is positive and less than $`1-\epsilon`$, as $`R_Q<T`$. Then

```math
K_\epsilon(1+\sigma\log T)T^\sigma
  \ll_\epsilon (1+\log R_Q)R_Q^{1-\epsilon}
  =o_\epsilon(R_Q\log R_Q)
```

uniformly for $`Q\ge B`$. For $`q\ge B`$ the right side of (6) is therefore at most $`\exp(-(1-\epsilon-o(1))R\log R)`$. For $`q<B`$ we use the same $`\sigma`$ for all of them, and by (1) of the statement

```math
\frac1N\sum_{q<B} n_q q^{-\sigma}
  \le B^{-1}\sum_{q<B}q^{-\sigma}\ll_\epsilon B^{-\sigma}.
```

This gives the same logarithmic bound. Since $`R\log R\le\log B`$, the error $`O_\epsilon(B^{-4})`$ is smaller still. Sending $`\epsilon`$ to zero proves the upper half of (2).

## 4. High moments for polynomial grid lengths

Use $`C=B^A`$ with fixed $`A\ge0`$. We improve the upper bound at the next order in the exponent by counting small divisors. For $`0<s<1`$, by grouping according to $`d=(n,b)`$,

```math
D_q(b)=\sum_{d\mid b}\frac{\varphi(b/d)}{b}\min(1,d/q)
  \le\sum_{d\mid b}\min(1/q,1/d)
  \le q^{s-1} H_s(b),\qquad H_s(b)=\sum_{d\mid b} d^{-s}. \tag{7}
```

Write $`Y=\log B`$, fix $`\lambda>0`$ and $`0<\eta<1/2`$, and put

```math
s=\frac{\lambda}{\log Y},\qquad
k=\left\lfloor\frac{(1-\eta)\log Y}
{\log(1+\exp(-(1-\eta)\lambda))}\right\rfloor.
```

For large $`B`$ these satisfy $`0<s<1`$, $`k\ge2`$. We claim the bound

```math
\sum_{b\le X} H_s(b)^k\le X\exp(o(Y)) \tag{8}
```

uniformly for real $`X\ge1`$. To see this expand $`H_s^k`$ by its nonnegative increments at each prime power. After counting multiples, the ratio of the left side to $`X`$ is at most

```math
\prod_p \left(1+\sum_{j\ge1}
  \frac{H_s(p^j)^k-1}{p^j}\right).
```

Here each increment $`H_s(p^j)^k-H_s(p^{j-1})^k`$ is bounded above by the displayed numerator. For $`p\le Y^{1-\eta/2}`$ use $`H_s(p^j)\le(1-p^{-s})^{-1}\ll 1/s`$. These primes contribute $`O(Y^{1-\eta/2} k\log(2/s))=o(Y)`$ to the logarithm.

At larger primes put $`h_p=(1+p^{-s})^k\le Y^{1-\eta}`$. Since $`H_s(p^j)\le(1+p^{-s})^j`$, the inner sum is bounded by

```math
\sum_{j\ge1}(h_p^j-1)/p^j\ll (h_p-1)/p
  \ll k Y^{1-\eta}p^{-1-s}.
```

Indeed $`h_p/p\le Y^{-\eta/2}`$ and the last inequality follows by the mean value theorem. These terms sum to $`O(k Y^{1-\eta}/s)=o(Y)`$, proving (8).

For $`q\ge B`$ use Hölder over all deleted labels at once in (4) and (7). Since there are at most $`N`$, the normalized sum of $`D_q(b)`$ over these labels is at most

```math
\left(\frac1N\sum_{q\ge B}q^{-k(1-s)}
\sum_{b\le CNq}H_s(b)^k\right)^{1/k}
  \le \exp(o(Y/k)) B^{-1+s+(A+2)/k}. \tag{9}
```

We used (8) and $`\sum_{q\ge B}q^{1-k(1-s)}\ll B^{2-k(1-s)}`$, by comparison to an integral for large $`k`$. For $`q<B`$ use Hölder separately at each $`q`$ with $`n_q\le N/B`$. This part of the normalized sum is at most

```math
\begin{aligned}
  &\exp(o(Y/k))\,B^{-1+1/k} C^{1/k}
    \sum_{q<B}q^{-1+s+1/k}\\
  &\hspace{25mm}\le \exp(o(Y/k)) B^{-1+s+(A+2)/k}.
\end{aligned}
```

The additional factor $`O(1/(s+1/k))`$ is absorbed into the exponential.

It follows that the upper limit of $`(\log F(B,B^A)+Y)(\log Y)/Y`$ is at most

```math
\lambda+\frac{A+2}{1-\eta}\log(1+\exp(-(1-\eta)\lambda)).
```

Send $`\eta\downarrow0`$, then take the infimum over $`\lambda>0`$. The minimum on the closed half-line occurs at $`\lambda=\log(A+1)`$, giving $`f(A)`$ in (3). When $`A=0`$ approach zero from above.
