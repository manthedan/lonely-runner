# Three successive congruences

[Main results and proof index](README.md)

Use the [maximizing gap and its row pairing](gap.md). Thus $`g=h-t>0`$, the residuals $`R,S`$ have total exponent $`\beta`$, and every admissible product of their divisors has exponent $`t_*=\beta-g`$. At least one such product exists.

## 1. A walk bound

Take a full restriction and fix an admissible product $`U V`$ with $`U\mid S,\ V\mid R`$ as in (18). Take fixed subfactors $`U_0\mid U,\ V_0\mid V`$, meaning assignments at each incidence with fixed exponents, and set $`r=[U_0 V_0]`$. Suppose that

* on no further full restriction does $`x,z,U_0,V_0`$ specify a positive-exponent divisor of either $`S/U_0`$ or $`R/V_0`$.

Then

```math
2g+t_*-r\le1+(3\beta-2r-\mu)_+. \tag{20}
```

Here and below a specification allows a subpower list.

Take a uniform incidence. It joins a row $`a_0=(x,y,u,v)`$ to an endpoint setting $`w_1=(x,z_1,U_0,V_0)`$. Resample an independent uniform incidence given $`w_1`$ to reach a row $`a_2`$, then resample an independent uniform incidence given $`a_2`$ to reach a last setting $`w_3`$. The three incidences, numbered $`1,2,3`$, are marginally uniform on the original restricted family. In all three the anchor $`x`$ is the same.

By [the row and setting counts](gap.md#3-the-only-admissible-exponent-among-the-remaining-factors), with probability $`1-o(1)`$ both visited rows have degree $`N^{g+o(1)}`$, the setting $`w_1`$ has degree $`N^{h-r+o(1)}`$, and the number of incidences with the same $`x,z_1,R_2,S_2`$ as the second incidence is at most $`N^{h-t_*+o(1)}`$. We can also require the [key](keys.md) of $`w_1`$ to have subpower multiplicity among the occupied settings. Here $`U_0`$ divides the coefficient at $`z_1`$ and $`V_0`$ the coefficient opposite to it, so the key lemma applies with the endpoints switched and $`r<A`$. For every fixed cutoff $`N^\delta`$ the settings above it number at most $`N^{2+r-\delta+o(1)}`$ by (7), too few to carry a full restriction by (19).

Use the six integers

```math
R_i'=R_i/V_0,\quad S_i'=S_i/U_0\quad(i=1,2),\qquad R_3,S_3.
```

With probability $`1-o(1)`$ their pairwise gcds are subpower. This is given for the factors of each one incidence. For the second incidence against the first, suppose a fixed gcd test above $`N^\delta`$ succeeds with positive probability. At each $`w_1`$ choose a first incidence maximizing the conditional probability of success over the independent second incidence. Its tested integer has a subpower list of divisors. Success with these choices specifies a divisor of exponent at least $`\delta`$ on a positive fraction of the second incidences, after passing to a subsequence and fixing a limiting exponent on a full restriction. This contradicts the hypothesis. For the third incidence against either earlier one, maximize over both earlier choices at each row $`a_2`$. Use the absence of any positive-exponent specified residual factor at a row from [Gap §2](gap.md#2-pairing-in-a-row). This proves the assertion for fixed cutoffs, which we send to zero slowly.

## 2. Counting the walks

Write $`M_a=u F y`$ and $`T_a=v E`$ for each row, so that the incidence condition is $`R M_a\equiv S T_a z\bmod x`$. The three steps yield

```math
\begin{aligned}
  V_0 R_1' M_{a_0}&\equiv U_0 S_1' T_{a_0} z_1 ,\\
  V_0 R_2' M_{a_2}&\equiv U_0 S_2' T_{a_2} z_1 ,\\
  R_3 M_{a_2}&\equiv S_3 T_{a_2} z_3.
\end{aligned}
```

Eliminating the intermediate terms gives

```math
P M_{a_0}\equiv J T_{a_0} z_3\pmod{x/e},\qquad
P=R_1' S_2' R_3,\qquad J=S_1' R_2' S_3, \tag{21}
```

where $`e=(V_0 T_{a_2},x)`$ is subpower. Indeed multiply the first line by $`S_2' R_3 T_{a_2}`$ and use the second and third lines before cancelling.

At fixed $`a_0,z_3`$ the possible ordered lists of the six integers on the good event number at most

```math
N^{(3\beta-2r-\mu)_++o(1)}.
```

Indeed fix $`e`$ at subpower cost. Then $`[P]+[J]=3\beta-2r`$, and distinct ratios $`P/J`$ in this range have spacing at least $`N^{\mu-2[J]-o(1)}`$ by (21), cross multiplication and $`(M_{a_0},x)\le N^{o(1)}`$. Use the interval of length $`N^{[P]-[J]+o(1)}`$ containing them. The bound $`(P,J)\le N^{o(1)}`$ and factorization give subpower possibilities at each ratio.

From $`a_0`$ and the first two stripped integers one recovers the key of $`w_1`$ up to subpower choices. Indeed guess $`d_0=(V_0,x)`$ at subpower cost and divide the first congruence by the unit $`V_0/d_0`$ modulo $`x/d_0`$ to get

```math
S_1' T_{a_0}\frac{U_0 z_1}{V_0/d_0}\equiv
d_0 R_1'M_{a_0}\pmod{x/d_0}.
```

The left coefficient has subpower gcd with $`x`$. By the key multiplicity bound on the good event this recovers $`w_1`$ up to subpowers.

Now at fixed starting row, fixed last label and fixed list of six integers the probability of the good walks with these data, conditional on that row, is at most

```math
N^{-g+r-t_*-g+o(1)}.
```

The first incidence is recovered from the row and $`w_1`$ at subpower cost, giving the first $`-g`$. The second must have specified $`x,z_1,R_2,S_2`$ since $`U_0,V_0`$ have been recovered. Use the ratio of the incidence count bound to the degree of $`w_1`$ for the middle cost. At the third step the last label alone specifies the incidence given the row, giving the last $`-g`$. Sum over the lists and at most $`N`$ last labels, then average over the starting row. Since the good walks have probability tending to one this proves (20).

## 3. A large admissible exponent

We claim

```math
t_*\ge 2A-1-2\epsilon. \tag{22}
```

Suppose otherwise. First consider a divisor of $`S`$ or $`R`$ of exponent $`f>0`$ that is specified by $`x,z`$ on a full restriction. We have

```math
f\le\beta-A.
```

To see this project the restricted family by (12), obtaining a critical family as in [Gap §2](gap.md#2-pairing-in-a-row). At $`x,z_1`$ a divisor of the first or second coefficient coming from the first incidence is specified. Apply the [slope theorem](../one-anchor/saturation.md) with $`G=1`$ and exponent $`\beta`$ to this projection. Its second branch gives the claimed bound. Its first branch would give an opposite coefficient specified on a further family of the same exponent, impossible by [the prescribed coefficient theorem](../slope-energy/README.md#1-the-prescribed-coefficient-theorem) if we have nonzero quotient in (12).

For completeness, we may always discard zero quotients here. Equality $`B_1 z_1=B_2 z_2`$ requires reduced pair height at most $`N^{\beta+o(1)}`$, so $`\beta=1`$ by the hypothesis in [Theorem 2](README.md#2-modular-slopes). If the zero quotients alone gave count exponent $`3`$, there would be $`N^{2-o(1)}`$ pairs of reduced height at most $`N^{1+o(1)}`$. Fix a first label with $`N^{1-o(1)}`$ such partners. The pair gcd divides that fixed label, so we can fix it at subpower cost. Thus $`N^{1-o(1)}`$ labels are on a common grid of length $`N^{1+o(1)}`$, which by Cauchy–Schwarz on their sums forces energy $`N^{3-o(1)}`$, a contradiction.

The specified divisor intersects the corresponding member of any admissible $`U,V`$ in a gcd of subpower size on a further full restriction. Indeed take a limiting gcd exponent. A positive exponent would decrease the setting count in (19) for $`U,V`$ by a power, since one could list this gcd from $`x,z`$ at subpower cost and list the remaining factors by their sizes. Taking the least common multiple on that side would therefore give a product of exponent $`t_*+f`$. But

```math
t_*+f<2A-1-2\epsilon+\beta-A\le A-2\epsilon.
```

This larger exponent is admissible and contradicts (18).

Thus there is no such specification, so (20) applies with $`U_0=V_0=1`$ and $`r=0`$. Recalling $`g=\beta-t_*`$, we get

```math
t_*\ge\min(2\beta-1,\mu-1-\beta)\ge2A-1
```

by $`A\le\beta\le1`$. This proves (22).
