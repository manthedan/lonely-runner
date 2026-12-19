# Maximizing the coefficient exponent omitted by a divisor

[Main results and proof index](README.md)

Here and for the [walk](walk.md) and [final count](profiles.md), assume

```math
D=0,\qquad 0<\pi<2A-1=\mu-2.
```

Suppose the smooth count of [Theorem 2](README.md#2-modular-slopes) fails to give a power saving. Fix $`d`$ at subpower cost and replace $`x`$ by $`Q=x/d`$, retaining the list arising from the multiples of this $`d`$. This preserves reduced pair heights, and energy cannot increase. Henceforth $`d=1`$ and the congruences are modulo $`x`$.

## 1. The gap

Call a smooth family critical at exponent $`h`$ when it satisfies (2) with $`D=0`$, the smoothness bound $`N^{\pi+o(1)}`$ and count at least $`N^{2+h-o(1)}`$ for some $`0<h\le1`$. Keep the fixed lists and allow further subsequences as in [Pairing](pairing.md). We have $`A\le h`$ and no critical family has count exponent greater than $`2+h`$. Indeed for the latter claim take the maximizing family of that chapter and use the existence of an intermediate divisor from [Finding the prime §1](primes.md#1-positive-modulus-loss), valid for $`\pi<A`$ irrespective of $`D`$. Its existence gives $`e=0`$.

Fix a small number

```math
0<\epsilon<\min( A-3/4,\ 2A-1-\pi )/100.
```

At height $`h`$ call a tag admissible if it assigns $`u\mid b,v\mid c`$ with fixed exponents satisfying

```math
L_h+\epsilon\le t=[uv]\le A-\epsilon,\qquad
L_h=2h-2A. \tag{15}
```

This implies (9). Such a choice is available from the factors of **any** smooth integer of exponent $`h`$, after restriction. Indeed apply the divisor argument just cited with $`A-\epsilon`$ in place of $`A`$. It gives exponent strictly between $`L_h+2\epsilon`$ and $`A-\epsilon`$. A factor of a product may always be split across the factors in any way that respects divisibility.

For any critical family and admissible tag, the argument of [Pairing §§1–3](pairing.md#1-assigning-divisors) through (13) still applies. Indeed we already know the maximum excess $`e`$ is zero. Consequently

* the number of occupied settings $`x,y,u,v`$ has exponent $`2+t`$,
* for the maximal specified factors $`F,E`$ of that argument the projected exponent $`\beta=2h-t-[F E]`$ satisfies $`A\le\beta\le1`$ and the projected records form another critical family.

We have used only maximality of $`e`$ here, so do not impose (14). The first assertion holds also on switching endpoints, with the same two factors specified. It applies on every restriction of count exponent $`2+h`$, which we will call a **full** restriction. In particular, on all but a negligible fraction of the records the number per setting is at most $`N^{h-t+o(1)}`$. For any fixed exponent excess, if the exceptional records had exponent $`2+h`$ then the settings available to them would have strictly smaller exponent than $`2+t`$. Send the excess to zero slowly. The same proof gives this count with $`t`$ replaced by the total exponent of any smaller pair of divisors of this tag, since the additional factors to complete the tag can be listed at cost at most their size up to subpowers.

Maximize

```math
g=h-t
```

over all these critical families and admissible assignments, on subsequences. This maximum is attained by diagonalization as in [Pairing](pairing.md). The inequalities (15) are closed, and $`g\ge\epsilon`$. Use the maximizing assignment for the rest of this chapter.

## 2. Pairing in a row

Carry out the construction in [Pairing](pairing.md). Call $`x,y,u,v`$ a row. We have fixed $`F,E`$ on each row, with

```math
b=u F R,\qquad c=v E S,\qquad [R S]=\beta.
```

All records here have the same signs of $`b,c`$. There are $`N^{2+t+o(1)}`$ occupied rows and the number of records of each row is $`N^{g+o(1)}`$. We call a record an incidence between its row and $`z`$. The row and $`z`$ determine the record. No divisor of $`R`$ or $`S`$ of positive exponent is specified by the row on any full restriction, by maximality of $`[F E]`$.

We can take further full restrictions when choosing any fixed number of dyadic bands, exponents or factorizations. On every full restriction the row pairing still gives a critical projected family.

Indeed, discard rows of degree below $`N^{g-o(1)}`$ by taking the loss sufficiently slowly to zero and using the bound on the total number of rows. The settings and residue keys cannot increase, and (11) already gave $`l=0`$, so kept keys still have subpower multiplicity. The pair exclusions based on maximality remain valid. In particular among $`N^{2+h+g+o(1)}`$ ordered pairs in a common row, all but a negligible fraction satisfy (12) with subpower coefficient gcd, using cutoffs tending to zero sufficiently slowly. The projection count in (13) is therefore unchanged in exponent. Each retained projected record $`x,z_1,z_2`$ has its two projected coefficients determined up to subpower lists by $`2\beta<\mu`$, as in that count. In particular it gives subpower lists for

```math
R_1,S_1,R_2,S_2 \tag{16}
```

by factoring the coefficients. We are free to choose one witnessing pair for each projected record.

## 3. The only admissible exponent among the remaining factors

After a further full restriction the number of values of $`x,z,R,S`$ is at most

```math
N^{2+\beta-g+o(1)}. \tag{17}
```

In fact keep first incidences with $`N^{g+o(1)}`$ good partners under the row pairing. We can do this by discarding those with more than half their partners bad, a negligible fraction since the degree is uniform up to subpowers and the pair exclusions save a fixed power for every fixed cutoff. For each remaining value of $`x,z_1,R_1,S_1`$ take one incidence giving it. Its good partners give $`N^{g+o(1)}`$ different $`z_2`$. By (16), each projected record comes from at most subpower many such values. Now use the $`N^{2+\beta+o(1)}`$ upper bound on distinct projected records. The bound (17) continues to hold on all further restrictions.

Take **any** factors $`U\mid S,\ V\mid R`$ assigned on a full restriction, with

```math
L_\beta+\epsilon\le [UV]\le A-\epsilon.
```

We will always take fixed exponents for each factor. By §1 and $`\beta\ge A`$ such choices exist. In the projected family (12), $`U_1`$ divides the first coefficient and $`V_1`$ divides the second. Thus we can assign these factors as an admissible tag at height $`\beta`$. This gives two inequalities.

* The number of settings $`x,z_1,U_1,V_1`$ has exponent $`2+[UV]`$ by §1. It is at most the bound (17) times subpower losses from listing divisors. Hence $`[UV]\le\beta-g`$.
* By maximality of $`g`$ applied to this new assignment, $`\beta-[UV]\le g`$.

Thus the **only** possible exponent for an admissible divisor of $`|R S|`$ is

```math
t_*=\beta-g. \tag{18}
```

This holds for every full restriction, using the convention in §2.

For a subtag $`U_0\mid U,\ V_0\mid V`$ with $`r=[U_0 V_0]`$, the original incidences therefore have

```math
N^{2+r+o(1)}\quad\text{settings }x,z,U_0,V_0 \tag{19}
```

on every full restriction. Indeed the preceding lower bound on the number of settings extends to these smaller factors since there are at most $`N^{t_*-r+o(1)}`$ extensions per setting. The upper bound uses sizes alone. Consequently outside a negligible fraction the degrees of these settings are $`N^{h-r+o(1)}`$, by the same high-degree argument as in §1 and the elementary bound on records at low degrees. Also at each $`x,z,R,S`$ the degree is at most $`N^{h-t_*+o(1)}`$ after negligible deletions, by using the bound for a whole admissible tag, which the residuals $`R,S`$ determine up to subpowers.
