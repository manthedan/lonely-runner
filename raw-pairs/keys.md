# Sharpness of the key count

[Main results and proof index](README.md)

Use the hypotheses of [Theorem 2](README.md#2-collisions-of-shorter-equations). We already have the upper bound

```math
\sum_K m(K)^2\le N^{2+t+o(1)} \tag{8}
```

and the fact that equal labels in a pair at the same key account for at most the number of settings times a subpower factor. For this application first partition the settings by dyadic ranges of $`U`$, of which there are subpower many. Within each range $`U_1W_2,U_2W_1\le N^{t+o(1)}`$. Use [the residue proof](../raw-walks/prepare.md#2-counting-representations), taking $`U,W`$ as the two left factors, and sum by Cauchy–Schwarz over the ranges for the upper bound (8). If the second moment reaches exponent $`2+t`$, one range reaches this exponent too. Distinct-label pairs in that range give (6), which determines the pair up to subpower choices by factoring its coefficients. This proves the second assertion of Theorem 2 once we have the lower bound in (5).

## 1. Residual factors

Consider any full restriction. Assume all three coefficient exponents equal $`h`$ and

```math
(bc,x)\le N^{o(1)}.
```

These properties are available on further full restrictions by [the preparation for odd paths](../raw-walks/prepare.md#1-restrictions). It suffices to prove the lower bound on such further restrictions. Indeed multiplicities can only decrease on removing records.

Fix signs. Among further full restrictions maximize $`s=[FG]`$ for positive factors

```math
|b|=U F R,\qquad |c|=W G S
```

where $`F,G`$ are specified by the setting $`(x,y,U,W)`$. This means each belongs to a list of subpower size at that setting. We may fix one choice per setting at subpower cost. The maximum exists by diagonal selection as in [the same preparation](../raw-walks/prepare.md#1-restrictions). Put

```math
\beta=[RS]=2h-t-s<\mu-1.
```

Further restrict to a dyadic band of setting degrees of full count exponent, with degrees $`N^{w+o(1)}`$, and to a band of key multiplicities $`N^{l+o(1)}`$ among those settings. Keep entire keys in this last selection.

There are at most $`N^{2+t+o(1)}`$ settings, so $`w\ge h-t`$. If $`w=0`$, then $`t=h`$ and the diagonal suffices for (5). Otherwise take ordered pairs of different records in each setting, of count exponent $`2+h+w`$. We have $`\beta>0`$ since at the setting the two residuals $`R,S`$ determine $`z`$ up to subpowers by

```math
U F R y\equiv\sigma W G S z\pmod x,\qquad
\sigma=-\operatorname{sgn}(bc).
```

Indeed $`(c,x)`$ is subpower and $`[z]=[x]`$.

On pairs retaining exponent $`2+h+w`$, we may require $`(R_1,R_2),(S_1,S_2)`$ subpower. If either were at least $`N^\rho`$ for some $`\rho>0`$ on a set of this exponent, choose a first edge in each setting with the most such partners. At most $`N^{w+o(1)}`$ first edges were eligible per setting, so we still have $`N^{2+h+o(1)}`$ second records. The divisor list of the chosen first residual specifies an extra factor of exponent at least $`\rho`$ on the second, a contradiction. Take $`\rho`$ slowly to zero.

## 2. The projection and reversal

Write $`g=(WG,x)`$, subpower, and form

```math
P_1 z_1\equiv P_2 z_2\pmod x,\qquad
P_1=g S_1 R_2,\quad P_2=g S_2 R_1.
```

Indeed cancel $`WG`$ in the congruence from eliminating $`y`$ and restore the modulus with $`g`$. Both coefficients have exponent $`\beta`$ and their gcd is subpower, by the residual gcd bounds and the pairwise coefficient gcd bound within each record. The labels $`z_1,z_2`$ are distinct since a primitive equation of this height is unique up to sign on each original triple, as $`2h<\mu`$.

Given $`x,z_1,z_2,P_1,P_2`$, recover $`g,R_i,S_i`$ up to subpowers by factorization. Guess $`F,G`$ at cost $`N^{s+o(1)}`$. Guess $`d\mid x`$ at subpower cost. Now

```math
F R_1\,\frac{U y}{W/d}\equiv\sigma d G S_1 z_1
\pmod{x/d}.
```

This determines the key up to subpowers by $`(b,x)\le N^{o(1)}`$. The setting costs $`N^{l+o(1)}`$ choices and determines the remaining data. Hence the tuple count exponent is at least

```math
2+h+w-s-l. \tag{9}
```

If $`\beta\le1`$ the tuples give records (2) of height at most $`N^{\beta+o(1)}`$, with a nonzero first coefficient since the height of $`z_1/z_2`$ is $`N^{\mu+o(1)}`$. Thus the upper exponent for (9) is $`2+\beta`$ by [the raw count](../raw-relations/README.md#1-statements). If $`\beta>1`$ the upper exponent is

```math
3+(2\beta-\mu)_+<2+\beta.
```

In fact at each triple $`x,z_1,z_2`$, different ratios $`P_1/P_2`$ have separation at least $`N^{\mu-2\beta-o(1)}`$ by the cross determinant and $`(x,z_1)\le N^{o(1)}`$. They lie in an interval of length $`N^{o(1)}`$ and have subpower multiplicity.

Consequently $`l\ge w-h+t`$. The settings number $`N^{2+h-w+o(1)}`$, so (8) forces equality and rules out the strict branch $`\beta>1`$. We have (5), proving Theorem 2.
