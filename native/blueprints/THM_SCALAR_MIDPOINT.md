# [THM_SCALAR_MIDPOINT](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [unrestricted midpoint]. Let $`A,B,C,D:\widehat{\mathbb Z}\to[0,1]`$ be measurable. At Haar-almost every primitive pair $`(x,y)`$, assume

```math
A(x),\quad B(y),\quad C(y+x),\quad D(y-x)
```

include a one or sum to at least two. Then the sum $`M`$ of the four **unrestricted Haar means** satisfies $`M\ge1`$. For $`0\le R=M-1\le10^{-16}`$, the summed $`L^1`$ distance to one of exactly 23 equality models is at most $`10^{13} R`$. All models are binary modulo 12. Write $`E`$ for the pair of rows $`C,D`$. Steps 9–11 specify every choice. Missing rows may be filled with zero.

Step 2 [price at two]. Given any primitive binary pair (inputs at two, with at least one odd), each row has its own conditional mean over odd places. Almost surely their sum $`S`$ and maximum $`m`$ obey

```math
S\ge4/3\quad\text{or}\quad S+m\ge2+\min(0.02,4(1-m)). \tag{1}
```

Indeed the odd determinants are units. To sharpen THM_TERNARY_CARRY, work on its finite quotients and notation. Without three, for $`S<4/3`$ its Step 2 gives $`m>1-10^{-4}`$ and other-row cost at least $`10(1-m)`$. With three assume $`F<4`$. In Step 5 a whole row of heavy symbols gives $`F+M_{\mathrm{row}}\ge6+14U/3`$ for largest row total $`M_{\mathrm{row}}`$ and deficit $`U\ge3-M_{\mathrm{row}}`$. With two heavy symbols in the row, the same bound there for $`u\ge0.1`$ gives $`F+M_{\mathrm{row}}\ge6.19`$ (both affine branches increase). For $`u<0.1`$, the same contradiction applies since a point without a heavy partner costs at least $`6(1.5-u)/7>1.2`$, whereas the other point costs at least $`0.9999`$. In Step 6 the only remaining possibility is one heavy line with $`A\ge1.2`$, giving $`F+M_{\mathrm{row}}>6.07`$. Division by three proves (1), which passes to limits by the same finite quantile reduction.

Step 3 [higher binary digits]. Write $`\Phi`$ for the weaker test $`S\ge4/3`$ or $`S+m\ge2`$. For a fixed parity pair, average down from higher digits, grouping $`C,D`$ by addition. Then $`\Phi`$ still holds for the three resulting means. To see this, first approximate the four conditional functions on $`\mathbb Z_2`$ by upper $`7/8`$ quantiles on each cell modulo $`2^k`$. They satisfy $`\Phi`$ at each primitive pair by union bound and monotonicity, and converge in mean by martingale convergence. Grouping preserves $`\Phi`$.

In a fresh binary digit the three rows have symbols $`i,j,i+j\bmod 2`$, with carries absorbed. Both components of the third row have the same dependence on this digit, even with distinct lower prefixes. Take the lower entry on each row. If incompatible, switch the row with least half-spread $`d`$ to its larger symbol. Compared with the three averages this compatible choice loses at least $`d`$ on the sum and gains at most $`d`$ on the maximum. Thus $`\Phi`$ passes to the averages. Iteration followed by convergence gives the assertion.

Step 4 [first digit]. Denote the odd and even means of each group by $`u_i,z_i`$ respectively, clipping to one if necessary. Clipping preserves $`\Phi`$ as it leaves a one. Each triple $`(z_i,u_j,u_k)`$ for $`\{i,j,k\}=\{1,2,3\}`$ passes. Suppose $`T=\sum_i(u_i+z_i)\le2`$ and sort $`u_1\ge u_2\ge u_3`$. If $`u_1\le2/3`$, put $`t_i=u_j+u_k`$. Then

```math
z_i\ge\min(4/3-t_i,1-t_i/2)\ge2/3-t_i/2
```

with equality in the latter only at $`t_i=4/3`$. Summing forces all odd values $`2/3`$ and all even values zero.

For $`u_1>2/3`$, if $`z_1>u_1`$ then $`z_2+u_3<2-2u_1<u_1`$, contradicting the test on the second triple. Hence $`z_1\le u_1`$, so $`z_1+u_2+u_3\ge2-u_1`$ with equality requiring $`z_1=u_1`$ or $`u_2=u_1`$. Thus $`T=2,z_2=z_3=0`$. The second triple now implies $`z_1+u_2\le u_1`$. Consequently the possibilities are a single complete group or

```math
z=0,\qquad u=(r,r,2-2r),\qquad 2/3\le r\le1. \tag{2}
```

This proves $`2M\ge T\ge2`$.

Step 5 [distance to the face]. There are 64 polytopes in the six-dimensional unit cube, choosing per triple either three times the sum at least four or twice the sum plus twice a designated entry at least four. The integral constraint rows have Euclidean norm at most six. By Cramer and Hadamard every vertex outside $`T=2`$ has $`T-2\ge6^{-6}`$. Hence for $`R\le10^{-16}`$ the weight on such vertices in any vertex decomposition within one polytope is at most $`2R\,6^6<1`$. Normalize the remaining part. Even restoring the clipped cost $`\le2R`$, the six original means differ coordinatewise from one Step 4 solution by at most $`H=10^6R`$.

Step 6 [the single rows]. For $`A`$ or $`B`$ with one full 2-adic input fixed, denote its conditional mean by $`a`$. By (1) the other means must sum to at least

```math
\psi(a)=\begin{cases}
  1-a/2,&a\le2/3,\\
  2-2a+\min(a-2/3,0.02,4(1-a)),&a\ge2/3.
\end{cases}
```

Indeed for $`a\le2/3`$ the first branch follows whether the maximum is $`a`$ or a partner. For $`a>2/3`$ and $`S<4/3`$ the maximum is $`a`$. Average the free input over its prescribed parity. Every other output is uniform in its parity class. Thus for each primitive parity pair the partner total dominates $`\psi(a)`$ almost surely, hence $`\psi`$ at the parity mean by continuity and monotonicity.

In (2) choose one of the two large groups which is a single row. Use the parity pair where this row is odd and the other large group is even. Since $`\psi`$ is 6-Lipschitz,

```math
\min(r-2/3,0.02,4(1-r))\le8H.
```

Thus the six original means are within $`\eta=10^8R`$ of a complete group, two groups active exactly on odds, or all three active on odds with mean $`2/3`$.

Step 7 [pair averaging]. Use THM_PROJECTIVE_MARGINAL Steps 1–4 in all odd places, testing all four forms at $`p\ge5`$ and a chosen pair at three. All chosen marginals are uniform. At three the other two have densities at most $`3/2`$. For either chosen pair the transition operator on centered functions has norm at most $`1/2`$, and off the centered indicator of divisibility by three it has norm at most $`1/4`$. This remains true on adjoining independent local coordinates to each side.

Indeed on the two first symbols at $`p`$ the conditional matrix is

```math
K=(J-U)/(p-1)
```

where $`J`$ is all ones. With $`k`$ tested kernels, $`U_{00}=1`$, $`U_{ij}=1/(p+1-k)`$ on unused punctured lines, and $`U=0`$ elsewhere. Thus $`U`$ is doubly stochastic and contracts $`\ell^2`$. At three it projects onto functions constant on nonzero symbols. Higher digits are independent. On product spaces use the orthogonal decomposition into constants and centered functions in each variable, first on cylinders then by density. Components involving any prime above three have norm at most $`1/4`$.

Step 8 [rounding]. In any such law with $`C,D`$ chosen, allow arbitrary independent local coordinates in place of the laws at two or three, keeping primitivity and absolute continuity. Suppose

```math
\mathbb E(A+B)\le350\eta,\qquad \mathbb E(C+D)\le1+1100\eta.
```

Put $`V=A+B+C+D-1`$. The original alternatives give $`V\ge0`$ and $`X(1-X)\le V`$ for each individual value $`X`$. Also $`|C+D-1|\le V+A+B`$. Hence

```math
\tfrac12(\operatorname{Var} C+\operatorname{Var}D)\le
  \operatorname{Var}(C+D)\le1800\eta.
```

Each mean $`b`$ of $`C,D`$ satisfies $`b(1-b)\le5050\eta`$, so each row is within $`11000\eta`$ in mean of a bit. The two bits are complementary by the bounds on the sum.

Step 9 [unbalanced models]. A single complete $`A`$ or $`B`$, or just $`A,B`$ active on odds, needs no further rounding. Otherwise consider each primitive parity pair $`(i,j)`$ of inputs where $`E`$ is active, so $`A,B`$ have means at most $`\eta`$ there. The pair $`(y+x,y-x)`$ at two is uniform over the two compatible pairs of classes $`(c,d)\bmod4`$,

```math
c\equiv i+j\bmod2,\qquad d\equiv c-2i\bmod4,
```

and independent Haar within each such pair, by solving the two linear equations. Use Step 7 for $`C,D`$. In each class pair $`\mathbb E(A+B)\le6\eta`$ (binary cost two and ternary cost $`3/2`$), so $`\mathbb E(C+D)\ge1-6\eta`$. Averaging the two pairs gives at most $`1+\eta`$, so individually at most $`1+8\eta`$. Apply Step 8. Each class decision is intrinsic by rounding the same unrestricted conditional mean.

If $`E`$ alone is complete, on evens choose the two $`C`$ bits freely and use complementary $`D`$ on the opposite even classes. On odds both pairings occur, so $`C`$ is constant and $`D`$ complementary. This gives eight models. If $`A`$ or $`B`$ and $`E`$ are active on odds, the odd $`C`$ bits are free and $`D`$ complementary under the unique active pairing. This gives eight more, besides the first three models.

Step 10 [balanced large rows]. All three groups have odd mean $`2/3`$ up to $`\eta`$ and even mean at most $`\eta`$. Use independent odd inputs at two and choose $`A,B`$ in Step 7. Then

```math
\mathbb E[(1-A)(1-B)]\le \mathbb E(C+D)\le1.5\eta
```

by the original alternatives. Therefore $`-\operatorname{Cov}(A,B)\ge1/9-3\eta`$. Write $`L`$ for the sum over $`A,B`$ of their squared $`L^2`$ residuals after conditioning on the single bit of divisibility by three. By Step 7 and $`2ab\le a^2+b^2`$,

```math
1/9-3\eta\le(\operatorname{Var} A+\operatorname{Var} B)/4-L/8.
```

Each mean $`b`$ has $`b(1-b)\le2/9+\eta`$. Thus $`L+\mathbb E[A(1-A)+B(1-B)]\le28\eta`$. The two rows round on these cells at combined cost at most $`56\eta`$, since $`\min(b,1-b)\le2b(1-b)`$ applied to cell means. Their odd means force both rounded rows to be the indicators of units modulo three.

Step 11 [balanced split]. Now take $`i\ne j`$ at two and at three force the odd input to have symbol zero and the even input a unit. Choose $`C,D`$ at primes above three. The two outputs run through pairs of units modulo twelve. In coordinates modulo four and three, each class $`(u,v)`$ of $`C`$ pairs with

```math
(-u,v)\ \ (i=1),\qquad (u,-v)\ \ (i=0)
```

for $`D`$. Given each such class pair their digits above moduli four and three are independent Haar. Conditioning at two costs at most two and at three at most three per input, so in each pair $`\mathbb E(A+B)\le6(56+1)\eta`$. Hence $`\mathbb E(C+D)\ge1-350\eta`$. Averaging over the four choices gives at most $`1+1.5\eta`$ by the odd means. Thus each costs at most $`1+1056\eta`$ and the sum on the omitted odd nonunit classes has conditional mean at most $`703\eta`$. Step 8 again gives complementary bits. Consequently $`C(u,v)=C(-u,-v)`$ for the rounded bits and $`D`$ is determined, giving four models.

All 23 choices have mass one and cover primitive pairs by the indicated parity and ternary checks. The distance bounds sum to less than $`10^5\eta`$ for $`\eta>0`$ and vanish at zero. A missing row must remain absent since a nonempty model row costs at least $`1/12`$. With $`D`$ missing there are seven choices, namely one whole row, two odd rows, or all three indicators of units modulo six. The oracles scalar_midpoint_binary, scalar_midpoint_models and scalar_midpoint_kernel check the 64 price branches, compatible classes, model coverage and the stochastic complements.

Step 12 [application]. In THM_ALL_RAYS this applies directly to the four fused activations whenever the primitive rays are a subset of these forms up to unimodular change and signs. In particular let $`F`$ be the ordinary scalar density averaged over all residue marks, zero beyond the height $`C_0\in[1,3]`$. At shear zero with $`\max(1,2C_0/3)<q<2`$ and $`0<h<q/2`$ the only possible positive rows are $`q,h,q-h,q+h`$, since $`2q-h>C_0`$. Thus almost everywhere

```math
F(q)+F(h)+F(q-h)+F(q+h)\ge1
```

with precisely the inverse above on the original marked densities in a near equality. Rows outside support are zero. This use requires no restriction on the conductor.
