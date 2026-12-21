# Applying the estimate to weighted triples

[Main results and proof index](README.md)

## 1. Ratio bounds

Take a family as in [Theorem 2](README.md#2-weighted-triples), with weight $`N^{2-o(1)}`$ and uniform exponents

```math
[D]=\mu\ge2.694,\qquad [h]=\alpha,\quad 0<\alpha\le1.
```

First the [weighted hypotheses](../three-omissions/README.md#1-weighted-triples) hold with ambient parameter $`3N`$ if necessary. In particular we may use [the ratio bounds](../pair-spectrum/schedule.md#1-the-first-ratio). For clarity put

```math
c_6=\frac{611844975235}{205569990094},\qquad
c_7=\frac{56309911777265}{19901404710906}.
```

The last row in that comparison excludes $`\mu/\alpha>c_6`$ since $`9-3\mu<1`$. The preceding row excludes $`c_7<\mu/\alpha\le c_6`$, since

```math
6+c_6-3\mu+(4-c_6)(1-\mu/c_6)<1.
```

As specified there, these two rows apply at any $`\mu>5/2`$ with those ratio conditions before the final numerical test. Thus

```math
\alpha\ge\mu/c_7>0.952.
```

## 2. Using one additive list

Fix one of the allowed sets in the third role, retaining weight at least $`N^{2-o(1)}`$ since their number is subpower. Take $`x\ge y`$ by orientation at the first two roles. Fix $`x,y`$ carrying weight $`\ge N^{-o(1)}`$. Fix also $`u=\gcd(x,y)/G`$, retaining this exponent, so $`G=\gcd(x,y,z)`$ is now fixed. Write $`q=\gcd(x,y)`$ and $`X=x/q,\ Y=y/q`$. Then $`[X]=\mu`$ since the largest two speeds agree up to subpowers, and $`u`$ is subpower.

Take $`c>0`$, so $`c=ut`$ with $`t`$ an integer by coprimality of $`u,z/G`$. We get

```math
bY\equiv-t z/G\pmod X.
```

For each fixed $`c`$ the weight is at most $`N^{o(1)}/c`$ by the divisor bound. Thus there are $`N^{\alpha+o(1)}`$ distinct $`t`$. Keep one record per value. We may restrict to $`(t,x)`$ subpower while retaining this exponent, by counting $`t`$ divisible by each divisor of $`x`$ larger than $`N^\epsilon`$ for fixed $`\epsilon>0`$ then sending $`\epsilon`$ slowly to zero. In particular $`f=(t,b)`$ is subpower since $`f\mid x`$ by primitivity. Fix $`d=(t,X)`$ at subpower cost. We have $`d\mid b`$ and $`(f,X)=d`$.

Set $`A=-b/f`$, $`C=t/f`$, $`M=X/d`$. Then

```math
(A,C)=(C,M)=1,\qquad A/C\equiv Y^{-1} z/G\pmod M,
```

by dividing the congruence by $`d`$ and cancelling the unit $`f/d`$. We have $`[C]=\alpha`$ and each $`C`$ occurs subpower many times. The distinct reduced fractions in this list give distinct residues modulo $`M`$ since $`2\alpha<\mu`$. Thus they supply the forbidden set $`\Omega`$ of [Theorem 1](README.md#1-modular-fractions). Indeed we may restrict the given set in the third role to multiples of $`G`$, divide by $`G`$, then multiply by the unit $`Y^{-1}`$ modulo $`M`$, all without increasing signed sumset sizes.

This proves the exclusion in the uniform-exponent case. The stated positive margin follows by contradiction. Otherwise take subfamilies of weight at least $`N^{2-o(1)}`$ with $`D\ge N^{2.694-o(1)}`$. Fix dyadic ranges of $`D,h`$ at subpower cost and take a convergent subsequence of the two bounded exponents.

## 3. Shorter relations in the critical family

In [the shorter-relation alternative](../critical-triples/README.md#1-statement) take those triples with any one position in such a union of additive sets, after division by the common integer. Their weight at $`D\ge N^{2.694-o(1)}`$ is $`o(N^2)`$. Indeed for heights $`\ge N^\lambda`$ with any fixed $`\lambda>0`$, the opposite divisibility condition there on $`c/u`$ gives the required one here on $`c`$ by summing at $`n/(n,u)`$ over subpower many subpower $`u`$, and similarly for the two other pairs. For $`h=N^{o(1)}`$ the [path estimate](../freeze/README.md#1-the-setting) applies to the original caps on $`c/u`$, since every pair here has reduced height $`D N^{o(1)}`$ and $`\log h>(\log N)^{1/2000}`$. These two tests suffice by taking $`\lambda`$ to zero slowly. This argument requires no bound on the common factors in the original pairs.
