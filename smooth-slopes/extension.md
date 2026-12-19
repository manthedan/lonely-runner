# Extending the bound up to the short-slope threshold

[Main results and proof index](README.md)

For $`D=0`$, the [preceding argument](profiles.md) gives [Theorem 2](README.md#2-modular-slopes) for $`\pi<\mu-2`$. Only the case $`\pi=1/2`$ of this result will be needed in this chapter. We give an extension to **every** $`\pi<A`$. In particular it also gives the larger interval in [Theorem 1](README.md#1-fourier-relations).

## 1. A second representation bound

For $`D=0`$ the [key lemma](keys.md) still holds with $`t<A`$ replaced by

```math
t\le1,\qquad P^+(uv)\le N^{1/2+o(1)}.
```

Indeed the proof uses $`t<\mu`$, $`2t<\mu`$, and a power saving for the number of distinct records in the congruence with new coefficients

```math
B_i=(M,Q)P_i/M,\qquad [B_i]=j,\qquad 0<j\le t
```

in [Representations §2](keys.md#2-applying-the-short-product-estimate). Both strict inequalities hold by $`\mu>5/2`$. The new coefficients are products of divisors of the tag factors, up to a subpower prefactor. Thus for the power saving we can now use the result at $`\pi=1/2`$, valid for every $`0<j\le1`$. The rest of that proof is unchanged.

Consequently [Pairing](pairing.md) through (13) applies unchanged if, in place of (9), one uses

```math
2h-2A<t<h,\qquad P^+(uv)\le N^{1/2+o(1)}. \tag{24}
```

Indeed $`t<h`$ gives (10), and $`2h-2A<t`$ gives the strict upper bound on the new height exponent used in (13). The only other use of $`t<A`$ in that argument is in the key lemma.

## 2. A projection with two large primes

Suppose we have a counterexample with $`D=0`$ and $`\pi<A`$. Take [the maximizing family](pairing.md). By [Finding the prime §1](primes.md#1-positive-modulus-loss) applied at this $`\pi`$ there is an assignment (9), and the maximal excess $`e`$ equals zero. The [projection](pairing.md#2-the-projected-congruence) gives a family of count exponent $`2+\beta`$ at height $`\beta=[R S]\in[A,1]`$ with coefficients

```math
B_1=(v E,Q) S_1 R_2,\qquad B_2=(v E,Q) S_2 R_1.
```

Before pairing restrict the incidences to a common limiting exponent $`p`$ of the largest prime factor of $`|R S|`$. This costs only subpowers in the count. The projection still works, since the result of the row pairing, as justified in [Gap §2](gap.md#2-pairing-in-a-row), uses only uniform row degree up to subpowers, the maximality in choosing the specified factors and the key multiplicity bound. Here the row includes $`d`$, as in Pairing. There is no need to maximize a gap or use the narrower cutoff in that justification.

We must have $`p>1/2`$. Otherwise the projected family itself contradicts the already proved result at $`\pi=1/2`$. Since $`\beta\le1`$, each contributing incidence has a single prime of exponent $`p`$, and we have

```math
1/2<p\le\pi<A.
```

Thus $`|B_1 B_2|`$ consists of two such primes and factors of exponent at most $`\beta-p<1/2`$ individually. The prefactor $`(v E,Q)`$ is subpower.

Choose one witnessing pair per projected record. On this new family take the tag consisting of **all** factors of the two coefficients other than these two primes, keeping each factor on its own side. After fixing exponents we have

```math
2\beta-2A<t=2\beta-2p<\beta,
```

so (24) holds at this height. Repeat Pairing through (13), which uses just maximality of the excess $`e=0`$. The next projected exponent $`\beta'`$ therefore satisfies $`\beta'\le1`$ and gives a family of count exponent $`2+\beta'`$. Also $`\beta'>0`$ by the degree bound (10) and subsequent recovery there, so $`\beta'\ge A`$ by [the short-product estimate](short.md).

Yet $`\beta'`$ is the exponent of the product left when we remove the tag and the additional specified factors. That product divides the product of our two primes. Hence

```math
\beta'\in\{0,p,2p\},\qquad p<A,\qquad 2p>1.
```

There is no possible value. This proves [Theorem 2](README.md#2-modular-slopes).
