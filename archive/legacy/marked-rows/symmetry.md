# Two ways to count marked completions

[Main results and proof index](README.md)

We prove [Theorems 1 and 4](README.md#1-rows-with-an-additional-divisor).

## 1. Preparation

The [raw count](../raw-relations/README.md#1-statements) bounds the count at height exponent $`h\le1`$ by $`N^{2+h+o(1)}`$, even with nonprimitive equations and both signs. At fixed labels the primitive equation is unique up to sign, for the cross product of two independent ones would be a nonzero integral multiple of the primitive label vector. This is impossible by $`2h<\mu`$ and the pair gcd bound in (1). Every nonzero integer of polynomial size has subpower many divisors.

On full restrictions we may assume

```math
[a]=[b]=[c]=h,\qquad (a,b),(b,c),(c,a),(bc,x)\le N^{o(1)}. \tag{9}
```

This follows from [the coefficient restrictions](../raw-walks/prepare.md#1-restrictions), with the case $`h=0`$ immediate. We can fix all signs and take limiting exponents of finitely many polynomial-size quantities by dyadic pigeonholing and subsequences.

For any fixed finite number of setting types with one choice at each record, one can take full restrictions to obtain uniform degree exponents. Keep common dyadic ranges of degrees of the original settings, retaining full exponent. For a type with original degree exponent $`w`$, this leaves at most $`N^{2+h-w+o(1)}`$ occupied settings. Successively remove settings of current degree below $`N^{w-\epsilon}`$, using the corresponding $`w`$ for each type. The total cost is at most $`N^{2+h-\epsilon+o(1)}`$ since each setting is removed at most once. Let $`\epsilon`$ decrease sufficiently slowly. This proves the assertion and shows that already uniform exponents persist on regularizing a further full restriction.

In the power-saving version of Theorem 3, failure along a subsequence gives a critical family admitting high-degree settings in the indicated universe of records and assignments. Keep the incidences with such settings. Each record contributes at most subpower many incidences by the divisor bound. Assign a single setting to each record retaining full count. The number of high-degree settings is bounded by the total incidence count divided by the degree threshold, so regularization yields a degree exponent at least the exponent of that threshold. This contradicts (7).

## 2. The projection

Use (6) and (8) of [the statement](README.md#2-partial-specification-of-the-other-coefficients), with limiting degree exponents $`w,w'`$ respectively. In particular $`t=h`$. Write $`b=\sigma_b U R`$ and $`c=\sigma_c W S`$, with fixed signs $`\sigma_b,\sigma_c`$ and positive factors. Then $`[RS]=h`$. Suppose $`w>0`$. In each setting (6) take ordered pairs of distinct records. Their labels $`z_1,z_2`$ are different by uniqueness, and there are altogether $`N^{2+h+w+o(1)}`$ pairs.

Put $`Q=xT`$, $`g=(W,Q)`$, so $`g`$ is subpower by (9). Eliminate the term in $`y`$ by taking the combination with multipliers $`R_2,-R_1`$:

```math
W(S_1 R_2 z_1-S_2 R_1 z_2)=\sigma_c x(a_2 R_1-a_1 R_2).
```

This is divisible by $`Q`$. Thus

```math
g S_1 R_2 z_1-g S_2 R_1 z_2=k x,\qquad T\mid k. \tag{10}
```

Indeed $`Q/g`$ divides the difference before multiplication by $`g`$. The integer $`k`$ is nonzero, by the reduced height of $`z_1/z_2`$ in (1), and $`|k|\le N^{h+o(1)}`$ by the sizes in (9).

## 3. The complementary setting

The raw count bounds the number of possible equations (10) with labels by $`N^{2+h+o(1)}`$. Given one of them, factorization recovers $`T`$ and $`R_i,S_i`$ up to subpowers. Thus we know a subpower list of complementary settings (8) for the first record. These give at most $`N^{w'+o(1)}`$ possibilities for that record. It determines $`y`$ and the second record then follows by its three labels. We have proved $`w\le w'`$.

Reversing the roles of $`y,z`$ and the complementary settings gives equality, since if either exponent is positive then so is the other. This proves Theorem 4. Putting $`U=1`$, $`W=|c|`$ gives Theorem 1, using the fixed signs.

A useful feature of (10) is that the mark survives without choosing it canonically from a divisor list. Also its exponent need not be small. No coprimality between $`T`$ and $`x`$ is assumed.
