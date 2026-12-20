# [BARRIER_FULL_DEPTH](../claims.jsonl) — independent deletions and a common winding

AI-assisted proof for independent review.

1. **Step 1 [uses THM_MAX_COPRIME_HALF, THM_W12C_WINDING_DUAL].** Fix any $`k\ge49`$ congruent to 1 modulo 4 and any positive integer $`M`$. At arbitrarily large maximum speed $`H`$ there are $`k`$ distinct pairwise coprime speeds, one even multiple of $`M`$ and every odd speed congruent to $`\pm1\bmod M`$, with the following properties at $`q=k+1`$.
* Every proper restriction strictly admits all positive halves with clearance $`1/q`$.
* The zero winding passes **all** relation tests of length at most $`c_{k,M}H`$ for one $`c_{k,M}>0`$. It is the winding of the open all-positive chamber immediately right of zero.
* The full list does not admit all positive halves even with the endpoints included. Ordinary unsigned clearance exceeds $`1/5`$.

2. **Step 2 [uses 1, THM_MAX_COPRIME_HALF Steps 2–12].** Use the [coprime construction](THM_MAX_COPRIME_HALF.md) for $`k`$ with $`s=0`$, prescribing the modulus $`qM`$. Let $`b`$ be its speed vector with each entry larger than $`q`$, as allowed by Step 11 there. All its forms are homogeneous integral in the underlying parameters. In those forms put $`X_i=1,E=2,D_j=1,A_L=1`$. This gives an integral vector $`a`$, with $`Y_i=1,C_j=3`$ and $`A_j=1+2(L-j)`$ at the indicated coordinates. Hence $`\min a_i=1,\max a_i=q/2`$.

3. **Step 3 [uses 2].** Take rational witnesses for the finitely many strict single-deletion and ordinary unsigned clearances of $`b`$, by openness. Let $`R`$ run through positive multiples of their denominators, $`2qM`$ and all $`|a_i b_j-a_j b_i|`$ for $`i\ne j`$. None of these determinants vanishes since $`(b_i,b_j)=1`$ would force $`b_i\mid a_i`$. Then

```math
V=Ra+b
```

has pairwise coprime entries. A common divisor of two divides their determinant with $`a`$, hence divides $`R`$ and both corresponding entries of $`b`$. All entries exceed one, so they are distinct. The residues and rational witnesses are unchanged. The homogeneous form constraints remain exact, so Step 3 of the coprime construction excludes full feasibility by the opposite unit residues of $`Y_0,Y_1`$ modulo $`q`$.

4. **Step 4 [uses 2–3].** Put $`b_*=\max_i b_i`$ and take $`R\ge b_*`$. For any integral relation $`m\cdot V=0`$ of length $`\|m\|_1<R/b_*`$ one has

```math
|R\,m\cdot a|=|m\cdot b|<R,\quad\text{hence}\quad m\cdot a=0.
```

The **same phase vector** $`a/q\in[1/q,1/2]^k`$ therefore witnesses all these zero-winding tests simultaneously. Since $`H\le qR`$, take $`c_{k,M}=1/(2qb_*)`$. Combining independent exact tests on all proper subsets with a common winding on all relations up to any sublinear length in $`H`$ cannot certify this sign. This conclusion concerns detection of a prescribed failing sign. No difficulty finding a different passing sign is asserted.

5. **Step 5 [check].** The exact verifier checks the saturation vector and both families of pair determinants in the symbolic specialization for $`k=49,53,\ldots,97`$. It also checks the support and the lifted deletion witnesses of the underlying coprime construction by that construction's checker. The argument at arbitrary height is Step 4.
