# One explicit cutoff

[Main results and proof index](README.md)

Take

```math
T=2^{2^{400}},\qquad J=T^{10T},\qquad H_0=J^5,\qquad Q=J^{14}.
```

We verify sufficiency. This is a bound from the proof and has no suggested numerical sharpness.

## 1. Lifting up to length $`90p`$

In [bounded modular lifting](lifting.md) take the length multiplier at most $`90`$. Then $`H_0`$ suffices for both the ratio $`e/M`$ and the bound $`|x(U)|/M`$. For $`p<64`$ this follows from $`5761!<T`$. In the inconsistent case, take a nonzero augmented minor of order one above the coefficient rank. To see divisibility by $`e`$ even with omitted columns, subtract the integer combination of **all** columns from the last column, using the modular solution. Every omitted column is in the rational span of the chosen ones, so the determinant does not change.

For $`p\ge64`$ use

```math
K=2+4\cdot8192^{24},\qquad L=(32K^2)^K.
```

The ambient lattice dimension is at most $`K`$. The number of states after refinement is at most $`L`$, since the reciprocal density from the progression construction is at most $`(16K)^K K^{K/2}`$ and the subdivision costs at most $`2^K`$. We have $`K+L<T`$. If all widths are zero, use the singleton progression. The dimension of the final parameter vector is at most $`K+L`$, and the number of groups of positions is at most $`12+3\cdot90=282`$.

Each comparison of two $`H_j`$ costs at most $`M`$ in circle distance. The twelve-term comparison in (2) of the lifting proof costs at most $`13M`$, and the fresh-block comparison in (3) costs at most $`5M`$. For the additive approximation on a coordinate the defect stays within $`13M`$ of zero as a real number since its step size is at most $`26M`$ and $`e>52M`$. The chord error is therefore at most $`39M`$. Negation and addition cost at most $`13M`$ each per coordinate. Thus (4) has error at most $`65KM`$. Each $`u_i`$ and the discrepancy between two visits to the same state are bounded by $`C_0 M`$ in the pertinent norms, $`C_0=5+65K`$.

Each adjusted edge on a signed walk differs from the difference of the first-visit values of its endpoints by at most $`2C_0M`$ modulo $`e`$. Hence a simple cycle costs at most $`3LC_0M`$ in (6), including removal of the signed $`u_i`$. The shortened path including its endpoint coordinate vector pairs with $`\theta`$ within $`(3L+1)C_0M`$ of the full group's residue, since the endpoint also costs at most $`C_0M`$. Thus for all rows in the correction system,

```math
|z|_*\le282(6L+2)<T^2,\qquad
\|z\cdot\theta\|_e\le(1+282(3L+1)C_0)M<T^3 M.
```

Work in the scaled coordinates of the lifting proof. If the row rank is $`t>0`$, the kernel lattice in their span has covolume at least $`t^{-t/2}`$ by the packing argument, using the cube inscribed in the ball of radius $`1/2`$. The Frobenius norm of a maximal independent row matrix is at most $`T^3`$. Its row lattice has index at most $`(T^3)^t t^{t/2}<J`$ in the kernel lattice in that span. The same volume bound with any one row replaced gives expansion coefficients of magnitude at most $`J`$. An integer relation obtained by clearing the index therefore has coefficients at most $`J^2`$ in absolute value. The sum of the matched small representatives in that relation has magnitude at most $`(T+1)J^2T^3 M<e`$, proving exact consistency.

The inverse least nonzero singular value is at most $`t^{t/2}(T^3)^{t-1}<J`$ by the same product bound. Thus the correction satisfies $`|\lambda_l|\le J^2M/m_l`$, also valid with zero correction in rank zero. Each new adjusted step has size at most $`(6T J^2+C_0)M`$. Enlarging the first-visit arcs as in the lifting proof gives total length at most $`2L(6T J^2+2C_0)M<J^3M`$. For each group add back at most $`2T J^2 M`$ from the endpoint. All signed sums have magnitude at most $`282(J^3+2T J^2)M<J^4M`$. Since $`e\ge J^5M`$, the required congruences give equalities.

## 2. Cancellation

In [weighted cancellation](cancel.md) one application of lifting with bound $`2M`$ costs the ratio $`2H_0`$. The long-line case can leave the outside weights bounded by $`(1+2H_0)M`$. The next application is in dimension one. Hence $`C_{90}=2H_0(1+2H_0)<J^{11}`$ suffices for the full proposition.

## 3. Assembly

With $`A=2^{40}`$ and $`B=2A+200`$ in the main argument let

```math
S=3(A+B),\qquad E_0=(2A+28)S+A+90.
```

It suffices that

```math
q>\max(200S,\ 4E_0+4S,\ 15S C_{90}),
```

which follows from $`q\ge Q`$. Indeed $`pq-88p-2\ge q`$ rules out the zero subspace. In the block argument we may take at least $`q-3A-90`$ initial unit blocks. The $`10(A+B)`$ reserved ones and the excluded set still leave at least $`q-A-B-10(A+B)`$ fresh blocks, enough for the proof.

The pair errors of the three choices $`F_i`$ are at most $`Sp`$, so their pairwise differences at the same argument are at most $`2Sp`$. Starting from the triple $`F_1(u)+F_2(v)+F_3(-u-v)`$ gives defect at most $`4Sp`$ for $`F_1`$. Its four-term cocycle identity lifts exactly since $`q>16S`$. All three choices are therefore within $`6Sp`$ of $`\chi`$. Completing an inside subset avoiding a reserve costs at most $`7Sp`$, and splitting the set in two costs at most $`14Sp`$. All prefix residues stay in this last interval about zero and individual steps have size at most $`14Sp`$, so they cannot cross the gap of length $`e-28Sp`$. The outside weights $`f_J`$ are bounded by $`15Sp`$, and the two sides of (4) in the main argument differ by at most $`30Sp<e`$ before proving equality.

In the fixed full inside packing at most $`2A`$ blocks have nonunit weights, each at most $`S`$. Comparing with another full inside packing changes the number of blocks by at most $`A+90`$ and the two remainders cost at most $`28S`$ in units of $`p`$. Thus every partial inside packing has excess at most $`E_0`$. For a total weight $`q+t`$ in units of $`p`$ there are at least $`q-2E_0-S`$ unit blocks and $`t\le E_0+S`$. The bound on $`q`$ permits the deletion in §4 of the main proof. Finally $`q>15S C_{90}`$ permits the cancellation in §5.
