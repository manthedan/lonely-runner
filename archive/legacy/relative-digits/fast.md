# Two labels on the largest scale

[Main results and proof index](README.md)

Use [the original window and notation](README.md#1-the-relative-gcd). No height bound is assumed.

**Lemma.** Take any two sequences $`J,R\to\infty`$. The probability of a triple of hits at distinct centers satisfying

```math
d\ge J,\qquad z>R\max(x,y)
```

is $`o(1)`$.

Suppose otherwise on a subsequence. By ordering the labels and dividing them into consecutive blocks of at most $`\delta N`$ entries for small fixed $`\delta>0`$, the pair bound discards all triples where $`z`$ lies in the same block as the larger of $`x,y`$, for a cost $`O(\delta)`$. One of the boundedly many block endpoints $`B_0`$ lies between $`\max(x,y)`$ and $`z`$ on a set of probability bounded below. Then $`B=B_0`$ or $`B=B_0/\sqrt R`$ gives

```math
x,y\le B,\qquad z\ge\sqrt R\,B
```

on a set of probability still bounded below. This is [the one-fast selection](../central-unbounded/fast.md#1-selection) with a varying ratio.

Apply [the slow window transfer](../relative-primes/windows.md#2-a-narrow-event-of-bounded-multiplicity) with these label tests. Choose its prime block growing slowly enough that every available prime $`Q`$ is $`o(R^{1/16})`$. At radius $`T/(QN)`$ the transferred event, including at most $`K`$ total hits for a fixed $`K`$, has probability $`\gg 1/Q^2`$.

Use a shift of radius $`\tau=1/(NB R^{1/4})`$. On every translate by a shift of absolute value at most $`\tau`$, a witnessing slow pair still hits at distinct centers at radius $`2T/(QN)`$. Let $`F`$ be the indicator of some such enlarged pair with labels at most $`B`$. Its mean is $`O(1/Q^2)`$ by the pair bound.

Let $`Z`$ count individual narrow hits at the fast labels $`v\ge\sqrt R\,B`$ using only ranks at most $`K`$ among the fast labels offering that center, ordered by speed. Every fast hit on the transferred event survives this test. Thus the probability of that event is bounded above by

```math
\int_0^1 Z(t)\frac1{2\tau}\int_{-\tau}^{\tau}F(t+s)\,ds\,dt
  =\int_0^1 F(t)\frac1{2\tau}\int_{-\tau}^{\tau}Z(t+s)\,ds\,dt.
```

Following [the fast comparison](../relative-cuts/reference.md#3-two-comparisons), majorize the inner average on the right by the sum $`Z^*`$ of periodized indicators of radius $`2\tau`$ at these fast centers with individual weights $`T/(QNv\tau)`$. Indeed the original radius $`T/(QNv)`$ is at most $`\tau`$. These rows include all reduced fractions at each included denominator, since at fixed $`v`$ the rank test depends just on the denominator. The mean of $`Z^*`$ is $`O(1/Q)`$, and each denominator has total row weight $`O_K(1/(QR^{1/4}))`$. Hence [Projection cuts (3)](../projection-cuts/scales.md) with exponent $`1/2`$ gives

```math
\operatorname{Var} Z^*\ll_K 1/(Q^2 R^{1/8}).
```

By Cauchy the integral is $`O_K(Q^{-3}+Q^{-2}R^{-1/16})`$, contradicting the transferred bound.
