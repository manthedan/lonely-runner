# The sharp moment exponent for distinct rational returns

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Near a random time, count the rational centers supplied by a list of integer speeds, counting a common center just once. We prove a uniform bound on every moment below three. At three there are examples with a logarithmically growing moment, even with comparable speeds. This strengthens [uniform integrability of the squares](../cluster-pairs/README.md#1-the-theorems).

## 1. The bound

Take a nonempty finite list $`V`$ of distinct positive integer speeds, of arbitrary size. Fix $`R>0`$ and $`N>2R`$. For uniform $`t`$ modulo one and $`0<s<N/2`$ put

```math
X_s(t)=\#\{z\in\mathbb Q/\mathbb Z:
vz=0,\quad \|t-z\|\le s/(Nv)
\text{ for some }v\in V\}.
```

Here $`vz=0`$ is in the circle. The distance is the shortest distance modulo one. At any one center the least speed offering it gives the longest interval, so we may always use just that speed there.

**Theorem 1.** Fix $`M>0`$. Suppose $`\mu=2R|V|/N\le M`$. For every $`\epsilon>0`$ and $`K\ge2`$,

```math
\mathbb E[X_R^2\,1_{\{X_R\ge K\}}]
  \ll_{M,\epsilon} \mu^2 (1+\log^+(1/\mu)) K^{-1+\epsilon}. \tag{1}
```

Here $`\log^+(x)=\max(0,\log x)`$. The constants are uniform even when $`R`$ varies. Consequently $`\Pr(X_R\ge K)\ll_{M,\epsilon} K^{-3+\epsilon}`$ and $`\mathbb E X_R^a\ll_{M,a}1`$ for every $`0<a<3`$. For such $`a`$ the family $`X_R^a`$ is uniformly integrable, so the moments pass to any limit in distribution. The estimates also hold after deleting or shortening intervals and for nonnegative weighted counts with total weight at most one at each center. For a sum of $`b`$ translates, (1) holds for $`K\ge2b`$ with the constant allowed also to depend on $`b`$. The uniform bounds without the $`\mu`$ factor hold for such sums at all $`K\ge2`$.

**Theorem 2.** At $`R=1`$ there are lists of $`N`$ speeds in one interval $`[B,2B]`$ on which

```math
\mathbb E X_1^3\gg\log N.
```

All but $`o(N^2)`$ pairs have $`\max(v,w)/\gcd(v,w)>JN`$ for every fixed $`J`$. A variant with at most $`N`$ speeds and additive energy $`o(N^3)`$ still has $`\mathbb E X_1^3\to\infty`$. These examples concern moments only. They do not give almost covers.

## 2. Proof of Theorem 1

It suffices to work on $`K\le X_R<2K`$ with $`K`$ sufficiently large, $`K\le |V|`$, and $`0<\epsilon<1`$. Take

```math
\delta=\epsilon/10,\qquad L=K^{1-\delta},\qquad
P=\frac{L}{32\mu},\qquad B_\mu=1+\log^+(1/\mu).
```

We have $`2PR<N/2`$. Use the primes $`P\le p<2P`$. At each $`p`$ assign the counted centers to classes $`j=\nu_p(v)`$ by taking the **largest valuation among speeds giving the hit at that time and center**. This choice will give an adapted count. In particular a speed whose interval at the center misses the current time does not enter this assignment. Denote the numbers assigned by $`X_j^{(p)}`$. Call a class large at this time if $`X_j^{(p)}\ge L`$.

* If at least half of $`X_R`$ is assigned to other classes, [the projection argument](projection.md) bounds the restricted second moment by $`O_{M,\delta}(\mu^2 L^{-1+\delta})`$ for every $`p`$. It uses a martingale estimate with the digits read in order of descending valuation.
* Otherwise the number of ordered pairs of different centers assigned to the same large class is at least $`(L-1)X_R/2`$. By [prime dilation](transport.md) the expected number of these pairs averaged over the primes is $`O_{M,\delta}(B_\mu\mu^2 L^{-1+3\delta})`$. The dilation preserves the large class as distinct centers even when the least offering speeds change. The two original centers leave a divisibility condition on the new pair.

Average over the primes. On this band $`X_R^2\le 2KX_R`$, so the total second moment there is

```math
\ll_{M,\delta} \mu^2\left(L^{-1+\delta}+B_\mu(K/L)L^{-1+3\delta}\right)
  \ll_{M,\epsilon} B_\mu\mu^2 K^{-1+\epsilon}.
```

Dyadic summation proves (1) at large $`K`$. The elementary bound $`\mathbb E[X_R(X_R-1)]\le\mu^2`$, recalled in [Projection §2](projection.md), handles all bounded $`K\ge2`$. The stated consequences follow by the tail bound and, for the translates, a union bound.

The proof uses the variance theorem on reduced fractions of Koukoulopoulos, Maynard and Yang as stated in [Projection cuts, scales](../projection-cuts/scales.md).

The [examples](sharp.md) prove Theorem 2. The [finite checks](checks.md) cover the two prime operations and the construction.
