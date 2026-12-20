# Positive half-arcs at every arity

[THM_POSITIVE_PROFILE](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [OBJ_W13C_LPLUS, OBJ_HALF_MULTIPLIER].** For any $`r\ge1`$ and $`x\in(0,1/2]^r`$, some positive odd integer $`m`$ has

```math
\{m x_i\}\in[\epsilon_r,1/2]\quad\text{for all }i,\qquad
\epsilon_r=24^{-2^{r-1}}.
```

Thus on any subgroup of $`\mathbb T^r`$ every prescribed closed half pattern occurring away from zero occurs with at least this clearance. Apply the multiplier after the coordinate sign changes. No connectedness is required.

2. **Step 2 [1].** Order $`a_i=\min(x_i,1/2-x_i)`$ decreasingly. Put $`M_0=1`$ and $`M_i=M_{i-1}8(2M_{i-1}+1)`$. Take the longest prefix $`1,\ldots,j`$ on which $`a_i\ge1/[4(2M_{i-1}+1)]`$. Partition coordinate $`i\le j`$ into $`8(2M_{i-1}+1)`$ equal cells. Two of the $`M_j+1`$ points $`2h x`$, $`0\le h\le M_j`$, agree on all these cells modulo one. Their positive index difference $`q`$ gives $`\|2q x_i\|\le a_i/2`$. With $`m=2q+1`$ the first $`j`$ residues stay in the required interval since $`8(2M_{r-1}+1)\le24^{2^{r-1}}`$. For $`i>j`$ we have $`m a_i<1/4`$. These residues either equal $`m x_i`$ or are greater than $`1/4`$ and at most $`1/2`$. Hence the minimum increases to at least $`\min(3\min_i x_i,\epsilon_r)`$. Iterate finitely and multiply the odd factors.

3. **Step 3 [1–2, BARRIER_W13C_LOCAL_ARITY].** For $`q\ge24^{2^{r-1}}`$, every restriction to $`r`$ speeds of any globally realized open half pattern is admissible with radius $`1/q`$. In particular the all-plus pattern on $`[q-1]`$ passes every such test independently. Globally the latter is impossible for $`q\ge3`$. Indeed $`t\in[1/q,1/2]`$ would force all $`jt\le1/2`$ through $`j=q-1`$ by induction, since the first crossing cannot jump past one and equality to one is forbidden. This excludes every fixed local arity.

4. **Step 4 [1, OBJ_MINOR_PROFILE].** Let $`\alpha_r`$ be the infimum of $`L^+(V)`$ over $`r`$ distinct positive integers $`V`$. We give effective finite determination of $`\alpha_r`$ and all its primitive minimizers. For $`r\ge2`$, $`0<\lambda<\alpha_{r-1}`$, every primitive positive $`r`$-tuple $`v`$ with distinct entries and $`L^+(v)\le\lambda`$ satisfies

```math
\sum_i v_i\le\left(\frac{r2^r}{\alpha_{r-1}-\lambda}\right)^{2^{r-1}-1}.
```

5. **Step 5 [4].** In a rational subspace $`E\supset\mathbb Rv`$ write $`A`$ for the sum of the absolute maximal minors of an integral row basis of $`E^\perp\cap\mathbb Z^r`$, taking $`A=1`$ for the full space. There is $`z\in E`$ integral with $`1\le z_i\le rA`$. Indeed in $`E\cap\mathbb R_{\ge0}^r`$ choose for each $`i`$ an extreme ray positive there, possible by slicing at coordinate sum one and using $`v`$. On the nonzero coordinates of a ray the restricted equations have nullity one, else perturb on the slice. Adjoin enough outside columns to those columns for full row rank. There is still just one dependence. Its signed minors give an integral generator with coordinates at most $`A`$ in modulus. Sum the $`r`$ chosen generators with the positive orientations.

6. **Step 6 [5].** If $`\dim E\ge2`$, take $`v_1`$ smallest, choose a nonzero rational direction in $`E`$ with first entry zero and another negative. Follow from $`v`$ to the first equality of two coordinates. All remain at least $`v_1`$. Clearing denominators gives a positive tuple in $`E`$ with at most $`r-1`$ distinct entries. By padding with other speeds if necessary, its circle reaches $`[\alpha_{r-1},1/2]^r`$. Subtract

```math
h z,\qquad h=(\alpha_{r-1}-\lambda)/(2r A),
```

so the resulting point of $`E`$ modulo one is at distance at least $`h`$ inside $`[\lambda,1/2]^r`$.

7. **Step 7 [6, THM_PROFILE_HEIGHT Steps 1–3].** Let $`d=\dim E-1`$. In $`E/\mathbb Rv`$ take the projected lattice of $`E\cap\mathbb Z^r`$ and the projected section $`E\cap[-1,1]^r`$ as unit ball. The projection from Step 6 is at lattice distance at least $`h`$, since a closer lattice vector would yield an interior circle point. By [relative width](THM_PROFILE_HEIGHT.md) the shortest dual norm is at most $`(2^d-1)/(2h)`$. Adjoining the corresponding equation and saturating gives a subspace one dimension smaller containing $`v`$, with

```math
A'\le(2^d-1)A/(2h)\le r2^r A^2/(\alpha_{r-1}-\lambda).
```

Start at $`A=1`$ and stop at $`\mathbb Rv`$ where the primitive cofactor vector gives $`A=\sum v_i`$. This proves Step 4.

8. **Step 8 [4–7].** Starting at $`\alpha_1=1/2`$, take a minimizing tuple for $`r-1`$. Every maximizing time is a positive half-endpoint $`(2j+1)/(2v_i)`$, since otherwise increasing time improves all phases. This also gives exact finite evaluation, with attainment since positive clearance superlevel sets are compact. Append a speed $`M`$ divisible by twice every speed and larger than all. Its zero phase kills all original maximizing times, so the new value $`\lambda`$ is strictly smaller than $`\alpha_{r-1}`$. Step 4 now gives a finite search for $`\alpha_r`$ and all primitive minimizers, proving strict decrease and existence inductively. Moreover $`\alpha_{r-1}`$ is the least accumulation point of the $`r`$-speed positive spectrum. Every lower cutoff sees only finitely many values by Step 4. As $`M`$ grows along these multiples, move an old maximizing time left by $`1/(2M)`$. The new phase is $`1/2`$, and the others remain on the required side with losses tending to zero. The values converge strictly from below, giving accumulation.

9. **Step 9 [7, THM_W13C_LPLUS_LOW_ARITY].** The exact $`\alpha_3`$ is $`1/8`$. Suppose $`v`$ is a primitive positive distinct triple with $`L^+(v)\le1/8`$. Apply Step 7 directly at center $`(5/16)\mathbf1`$, $`h=3/16`$, yielding a primitive relation $`m`$ of $`\ell^1`$ norm $`3\le b\le8`$. In $`m^\perp`$ modulo one the distance from this center in maximum norm is $`\|(5/16)\sum_i m_i\|/b`$ by distributing the error with the signs of $`m`$. The coordinate sum has absolute value at most $`b-2`$ and parity $`b\bmod2`$. Thus the distance is at most $`5/48`$ for $`b=3`$, $`3/32`$ for $`b=4`$, and $`1/(2b)`$ otherwise. Apply Step 7 at this new point with $`h`$ equal to $`3/16`$ minus the distance bound, $`d=1`$. Then $`\sum v_i\le b/(2h)<42`$, using the strict improvement over $`h=1/12`$ for $`b=7,8`$.

10. **Step 10 [9].** Exact enumeration by the endpoint rule in Step 8 on the 1,400 primitive triples of sum $`<42`$ gives equality only on $`(1,2,4),(1,3,4)`$ and no smaller value. The finite replay uses the shared positive-half oracle. Thus every three-element restriction of all-plus passes already for $`q\ge8`$, and eight is optimal over arbitrary triples.

## Sharp scale for the locality obstruction

11. **Step 11 [OBJ_HALF_INTERVAL].** Consider a positive integer set $`S`$ of minimum 1 and maximum $`M`$ whose positive half-times on $`[0,1)`$ are exactly $`(0,1/(2M)]`$, as holds for $`\{1,2\}`$. For an integer $`1\le a\le M`$ put

```math
S'=(a+1)S\ \cup\ \{1,a\},\qquad M'=(a+1)M.
```

At every positive half-time of $`S'`$, $`y=\{(a+1)t\}\in(0,1/(2M)]`$. Since $`t,\{at\}`$ lie in $`(0,1/2]`$ their sum is at most one with nonzero residue, so equals $`y`$. Thus $`t<1/(2M)`$, $`at<1/2`$ and $`y=(a+1)t`$. Conversely every $`t\in(0,1/(2M')]`$ works. The interval property is stronger than the value alone, since $`L^+=1/8`$ on $`(1,3,4)`$ also occurs at $`3/8`$.

12. **Step 12 [11].** Starting at $`D_0=2`$ and taking $`a=D_j`$ at each step gives $`D_{j+1}=D_j(D_j+1)\ge2^{2^{j+1}}`$ on $`2j+4`$ distinct speeds. Therefore for $`r\ge2`$, by padding,

```math
24^{-2^{r-1}}\le\alpha_r\le 2^{-1-2^{\lfloor(r-2)/2\rfloor}}.
```

The decay is doubly exponential.

13. **Step 13 [3,11–12].** For $`q=k+1\ge3`$ take the last $`D_j\le k`$. If $`D_j>q/2`$, its example already kills all-plus. If $`D_j<q/2`$, apply Step 11 with $`a=\lfloor k/D_j\rfloor-1\in[1,D_j]`$. The new maximum is at most $`k`$ and at least $`q-D_j>q/2`$. If $`D_j=q/2`$, the only candidate is $`t=1/q`$ and adjoining $`D_j+1\le k`$ kills it. Thus

```math
r_*([k],(+)^k)\le 2j+4\le 2\log_2\log_2 k+4.
```

Together with Step 3 this proves $`r_*([k],(+)^k)=\Theta(\log\log k)`$.
