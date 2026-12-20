# From two primes in a displacement to two factors in a coefficient

[Results](README.md) · [Weighted argument](weights.md)

## 1. A cutoff

Use the tests of Theorem 1. At a fixed pair each specified nonzero displacement $`D_{xy}`$ has probability at most $`2T/(NX)`$, and

```math
|D_{xy}|\le M=\lfloor 2TX/N\rfloor
```

by [the displacement calculation](../reciprocal-factors/records.md#3-counting-possible-denominators-at-a-pair). We have $`X\ge N^{1+\rho}`$. Thus the probability of any tested triple with $`0<|D_{xy}|<X/(NL)`$ is $`O(1/L)`$ by summing over pairs, which we can discard.

In each case of Theorem 1 the minimum height under consideration now tends to infinity. When $`d\le N^{o(1)}`$, use $`H\ge f=|D_{xy}|/d`$. When $`X\le NH N^{o(1)}`$, use the lower bound on $`X`$. In the other case there is an explicit height restriction. We can therefore discard, at cost $`o(1)`$, all tested triples with

```math
D_0=\max(x,y,z)/G>N^{2B+5}.
```

Indeed the short primitive normal on the speeds is then unique up to sign, by taking a cross product, so choosing one witness uses [the central estimate](../central-unbounded/README.md#2-a-raw-estimate) with all completion caps one. In particular $`X\le D_0\le N^{2B+5}`$ henceforth.

## 2. Small common divisor

Fix $`0<\delta<\rho/6`$ and consider $`d\le N^\delta`$. For most integers in $`[1,M]`$ we can find two distinct prime factors in

```math
N^\delta<p\le N^{\rho/3}.
```

Here the exceptional proportion tends to zero as $`\delta\downarrow0`$ after the upper limit in $`N`$, uniformly in the pair. For a uniform integer the number of such prime divisors has mean

```math
\sum_p 1/p+O(N^{\rho/3}/M)
  =\log(\rho/(3\delta))+o(1)
```

by Mertens' theorem, since $`M\gg N^\rho`$. Its second factorial moment is at most $`(\sum_p1/p)^2`$, by counting multiples of products. Chebyshev gives the assertion.

Apply this exceptional proportion once at each pair to $`|D_{xy}|`$ with either sign. Its contribution over all pairs is at most a fixed constant times the proportion, using $`M\le 2TX/N`$ and the cost per displacement. There is no multiplication by the number of sets or prescribed coefficients. Each of the two prime factors in a remaining displacement survives division by $`d`$. Thus $`f\ge N^{2\delta}`$ has two factors of size at least $`N^\delta`$.

At each time with any remaining success choose one witness. At a pair weight each resulting record by $`N^2`$ times its probability of selection. Then (4) holds with $`C_1=8T^2`$, because $`m\mid f`$ requires $`m\mid D_{xy}`$ and there are at most $`2M/m`$ relevant signed multiples. The records satisfy (3) with $`A=2B+5`$ and $`\epsilon=2\delta`$, since $`u\le c\le N^B`$ and the normal gives the congruence. The [two-factor saving](weights.md#1-two-large-factors) with factor exponent $`\delta/2`$ gives $`o(1)`$ weight uniformly at every pair. Undoing the normalization and summing proves

```math
\lim_{\delta\downarrow0}\limsup_{N\to\infty}
\Pr(\text{a tested triple with }d\le N^\delta)=0. \tag{7}
```

## 3. Large common divisor

Fix $`\delta`$ as above and use $`d>N^\delta`$. Except on an event of probability $`o(1)`$ all these triples satisfy $`D_0\le X N^{o(1)}`$. Indeed [the relative gcd estimate](../relative-primes/README.md#1-relative-gcds) gives $`u=N^{o(1)}`$ for the remaining polynomial range of $`D_0`$, and [the speed ratio estimate](../relative-digits/README.md#1-the-relative-gcd) gives $`z/x\le N^{o(1)}`$. Now the cross product identity [used in the normalization](../relative-digits/progressions.md#1-normalization) gives

```math
dH\le 2T D_0/N,\qquad X\ge NH N^{\delta-o(1)}. \tag{8}
```

This rules out $`X\le NH N^{o(1)}`$. With the prescribed subpower bound on $`d`$ itself there is nothing to check here. Together with (7) this proves the first setting of Theorem 1.

In the other setting choose $`\gamma<1`$ greater than $`\max(2\alpha,\alpha+\xi)`$. The hypotheses of [the convex progression test, Theorem 1](../convex-steps/README.md#1-statements) hold. Indeed the doubling bound there follows from $`\alpha<\min(\theta,\gamma/2,\gamma-\xi)`$, and $`\xi<\min(\theta,\gamma)`$. The height requirement follows from (8) and $`|Z|\le N^{1+o(1)}`$ because $`L^\gamma=o(L)`$. This gives probability $`o(1)`$ for fixed $`\delta`$. This step uses no list of values for $`b`$. Finally use (7), proving the second setting of Theorem 1.
