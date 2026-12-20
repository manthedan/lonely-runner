# A digit step with little uncertainty

[Results](README.md) · [Information](information.md)

## 1. Conditioning on all preceding summands

Fix $`n`$ as in Theorem 2, and always condition on the data and order. Take $`b`$ independent copies of the sum vector $`S_A`$ given these data, writing $`S_{p,i}`$ for their entries. At prime $`p`$ use the total

```math
V_p=\sum_{i=1}^b S_{p,i}.
```

Write $`P_p`$ for the conditional law of $`V_p`$ given all preceding totals. Write $`Q_p`$ for the law given all preceding summands $`S_{t,i}`$ for $`t\prec p`$. Then

```math
\mathbb E\prod_{p\in A}
  \frac{P_p(V_p)}{Q_p(V_p)}\le1. \tag{11}
```

Indeed at each step the factor has conditional expectation at most one given the finer prefix, by summing over the support of $`Q_p`$. Zero denominators occur with probability zero. Apply successive conditioning from the last step.

By Theorem 1 at $`nb`$ and the chain rule, $`-\sum_{p\in A}\log P_p(V_p)\le C_r H`$ with probability tending to one for every fixed $`b`$. Hence by (11)

```math
\sum_{p\in A}-\log Q_p(V_p)\le (C_r+1)H
```

with probability tending to one. In particular, for any $`t>0`$ at a uniform $`p\in A`$,

```math
\limsup_{T\to\infty}\Pr\{\max Q_p<e^{-t}\}
  \le 2(C_r+1)/t. \tag{12}
```

Indeed on the good event with $`|A|\ge H/2`$ each such prime contributes at least $`t`$ to the sum.

## 2. A convolution bound

Suppose $`k\ge2`$ independent variables in $`\mathbb F_l`$ with prime $`l`$ each have largest atom at most $`1-\delta`$, $`0<\delta\le1/2`$. Their sum has largest atom

```math
\ll (k\delta)^{-1/2}+l^{-1}. \tag{13}
```

To verify this, Fourier inversion and Hölder reduce to the same bound on the normalized frequency average of $`|\widehat\mu|^k`$ for one of the laws $`\mu`$. Take the difference $`D`$ of two independent draws from $`\mu`$. Then $`\Pr(D\ne0)\ge\delta`$. Thus

```math
|\widehat\mu(\xi)|^2\le 1-\delta+
  \delta\mathbb E[\cos(2\pi\xi D/l)\mid D\ne0].
```

Raise to the power $`k/2`$ and apply Jensen to the conditional average of the nonnegative numbers $`1-\delta+\delta\cos(2\pi\xi D/l)`$. For fixed nonzero $`D`$ the product $`\xi D`$ is uniform over frequencies. The required average is therefore bounded by

```math
\frac1l\sum_{j=0}^{l-1}
\exp(-c k\delta\,\|j/l\|_{\mathbb R/\mathbb Z}^2)
  \ll (k\delta)^{-1/2}+l^{-1}
```

by integral comparison. Adding any further independent terms preserves this upper bound.

## 3. Finishing the prediction

Suppose (2) fails. Along a subsequence, on a set of data, orders and sampled primes of probability at least $`\delta>0`$, the largest conditional atom of $`S_p`$ given its prefix is at most $`1-\delta`$ with prefix probability at least $`\delta`$. This follows by averaging and decreasing $`\delta`$, which we take at most $`1/2`$.

The $`b`$ prefixes are independent given the data, order and prime. For every sufficiently large fixed $`b`$, on the indicated set there is conditional probability at least $`1/2`$ of having this atom bound for at least $`k=\lfloor b\delta/2\rfloor`$ of the prefixes. Given all prefixes the current summands are independent with their respective prefix laws. Thus $`Q_p`$ satisfies (13) with $`l=l_p`$ in this event, ignoring the vanishing digit failures.

First choose $`t`$ with $`2(C_r+1)/t<\delta/2`$, then $`b`$ large enough to make the first term in (13) with its absolute constant smaller than $`e^{-t}/2`$. Since $`l_p\ge H^2/2`$, this contradicts (12). Theorem 2 follows.

For Corollary 3 choose a uniform permutation and restrict the sampled prime to its first $`\lfloor\theta |A|\rfloor+1`$ positions. The prediction error in this sampling still tends to zero since the conditioning event has probability bounded below. Disclose all primes in this initial segment except the target, with their sums. They form a uniform subset of the stated size, and the target is uniform. One can simulate the segment order given the disclosed set and target, independently of the sums, then use the successful prefix predictor. An optimal guess from the disclosed values has no larger error. Finally take $`\theta`$ tending to zero by a diagonal choice.
