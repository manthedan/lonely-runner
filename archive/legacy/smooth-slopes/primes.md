# Finding the prime

[Main results and proof index](README.md)

We finish [Theorem 2](README.md#2-modular-slopes) when $`D>0`$, and give a shorter proof for a smaller range when $`D=0`$. In the [maximizing family](pairing.md) we have

```math
3/4<A\le1,\qquad A\le h\le1-D,\qquad L=2h-2A.
```

In particular $`L<A`$ and $`h-L>L`$. To see both, use $`4A>3\ge3h`$. All prime factors under consideration have exponent at most $`\pi+o(1)`$ in the sense that their current logarithms to base $`N`$ satisfy this bound. We may take limiting exponents on any subfamily retaining the count exponent.

## 1. Positive modulus loss

In either case our assumption implies $`\pi<A`$. We obtain a divisor $`u`$ of $`|b|`$ with

```math
L<[u]<A.
```

Take a limiting exponent $`p`$ for the largest prime factor of $`|b|`$. If $`p>L`$, take this prime. If $`L/2<p\le L`$, remove this one prime from $`|b|`$. The resulting divisor has exponent $`h-p\ge h-L>L`$ and $`h-p<A`$ since $`h-L/2=A`$. If $`p\le L/2`$, accumulate prime factors with multiplicity until the product first exceeds $`N^{L+\epsilon}`$ for a sufficiently small fixed $`\epsilon>0`$. This is possible since $`h>L`$. Its limiting exponent is at most $`3L/2+\epsilon<A`$, using $`3h<4A`$.

Take $`v=1`$ and use the assignment $`u,v`$ in [the pairing argument](pairing.md#3-counting-the-projections). Its conclusions $`e=D=0`$ dispose of the case $`D>0`$.

## 2. No positive loss

For this section only assume $`D=0`$ and $`\pi<(3A-2)/2`$. Use

```math
L+2\pi\le 2-2A+2\pi<A.
```

Choose a fixed $`\epsilon>0`$ with $`L+2\pi+2\epsilon<A`$. Accumulate prime factors of $`|b|`$ until their product $`u`$ first exceeds $`N^{L+\epsilon}`$. Take $`v=1`$. Along a further subsequence and family of the same exponent the total assigned exponent $`t`$ satisfies

```math
L<t\le L+\epsilon+\pi<A.
```

By (14), on a further family of the same exponent we can take $`F\mid b/u,\ E\mid c/v`$ specified by $`x,d,y,u,v`$ with

```math
[F E]\ge h-t\ge A-t>\epsilon.
```

Accumulate prime factors of these two integers until their product first exceeds $`N^\epsilon`$, using each occurrence on the side from which it came. Write the chosen factors as $`F'\mid F,\ E'\mid E`$. The new assignment $`u'=u F',\ v'=v E'`$ has, after the same type of restriction, total exponent

```math
t+\epsilon\le t'=[u'v']\le t+\epsilon+\pi<A.
```

The first conclusion of [the pairing argument](pairing.md#3-counting-the-projections) requires $`N^{2+t'+o(1)}`$ distinct new settings. But the original $`N^{2+t+o(1)}`$ possible settings specify $`F,E`$ and hence $`F',E'`$ up to subpower lists by the divisor bound. They cannot give so many new settings. This contradiction proves (3) in the smaller range. The [gap argument](gap.md) treats $`\pi<\mu-2`$ and [the extension](extension.md) reaches the full range for $`D=0`$.
