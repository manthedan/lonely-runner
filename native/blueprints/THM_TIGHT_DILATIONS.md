# THM_TIGHT_DILATIONS

[THM_TIGHT_DILATIONS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_VALUATION_COUPLING, THM_PRIME_DILATIONS].** Replace the fixed height in [Prime Dilations](THM_PRIME_DILATIONS.md) by

```math
\lim_{C\to\infty}\limsup_N |V_N\setminus[1,CN]|/N=0.
```

Retain almost coverage. Take a subsequence giving a weak profile $`F`$ as there, now on the entire positive axis. For Borel $`A`$ set

```math
\mathcal M_A=\sup_{\pi}\int_A\int G(x,\nu)\,d\pi_x(\nu)\,dx,
  \qquad \mathcal M=\mathcal M_{(0,\infty)},
```

with unit average $`G`$ and absolutely continuous couplings of individual geometric marginals from Prime Dilations Step 7. Then

```math
\mathcal M\ge3873307/5045040>3/4. \tag{1}
```

In particular a unit average additive in the individual valuations gives this lower bound on raw mass, with no joint selection hypothesis. If $`\mathcal M<\infty`$, also [Prime Dilations (1)](THM_PRIME_DILATIONS.md) holds on the subsequence, even restricting the multiplier list in that test to $`m\le P`$. Assume henceforth $`\mathcal M<\infty`$. Then $`\mathcal M_{[R,\infty)}\to0`$ since on disjoint unit intervals one may assemble independently chosen measurable families into a single family.

2. **Step 2 [uses INPUT_RAY_MARKS].** For each integer $`P`$ one may use a **separate** further extraction of the subsequence having the given $`F`$. All resulting data may depend on $`P`$ except $`F`$ and $`\mathcal M`$. Use [horizontal transport](../../archive/legacy/shifted-diagonal/transport.md#1-reading-a-horizontal-index). A real frame, original profinite index row and two-variable coefficient $`z`$ determine conditional void probabilities

```math
H_D(x_v,J_v,R_v z)
```

on each primitive line $`v`$ at a finite set $`D`$ of positive multipliers. Here $`x_v>0`$, $`J_v\in K=\widehat{\mathbb Z}`$ and $`R_v`$ denotes coefficient restriction. Given these ordinary data and $`z`$, different primitive lines are independent. In particular $`H_D`$ is the void function of an array on positive multipliers at $`(x,J,Z)`$, with

```math
H_D(hx,hJ,T_h Z)=H_{hD}(x,J,Z),\qquad
\int(1-H_{\{1\}}(x,J,Z))\,dZ=F(x,J) \tag{2}
```

almost everywhere. Here $`T_h`$ is scalar substitution and $`Z`$ has coefficient Haar law. These are the consistency and horizontal marginal of the input. The limiting marked lattice covers almost surely. Truncate to $`x\le C`$ with cost at most $`2\limsup_N|V_N\setminus[1,CN]|/N`$, pass to the limit on bounded boxes with null boundaries and then let $`C`$ grow.

3. **Step 3 [uses 2, INPUT_FIBER_TILT].** For fixed $`0<a<1`$ take independent uniform $`s\in[a,1]`$, $`t\in[0,1]`$, $`u\in[0,\xi]`$, $`0<\xi<a^2/4`$. Use the real frame of [Diagonal Frames (9)](../../archive/legacy/diagonal-frames/diagonal.md#4-ordinary-frame-changes-and-the-tail) with columns

```math
(x,y)=(ms+u y,(mt+n)/s).
```

An active column $`x>0,\ |y|<1`$ has $`m\ge1,\ -m\le n\le0`$, and conversely the vertical test suffices in that range. Write the original index as $`m i+n j`$. At primes $`p\le P`$, take $`i`$ uniform on units, $`j`$ independently uniform on $`p^L\mathbb Z_p`$, $`L\ge1`$. At higher primes initially retain uniform primitive rows. Use the usual conditional law of remaining ordinary data. These changes are absolutely continuous on local lifts. One can further apply the [coefficient tilt](../../archive/legacy/diagonal-frames/diagonal.md#3-concentrating-a-coefficient-fiber) of [Rough Pencil Step 9](LEM_ROUGH_PENCIL.md), preserving the full one-line coefficient marginal at every such column.

4. **Step 4 [uses 1–3].** The expected number of hits with $`m>B`$ in this law is

```math
\ll_a \mathcal M_{[a B/2,\infty)}, \tag{3}
```

uniformly in $`P,L,\xi`$ and the coefficient tilt. By (2) count with $`F(x,m i+n j)`$, allowing at most a factor $`\zeta(2)`$ to replace primitive rows above $`P`$ by unrestricted independent $`i,j`$. At fixed $`u`$, the change from $`(s,t)`$ to $`(x,y)`$ has absolute Jacobian $`m^2/s`$. For $`|y|<1`$ we have $`a m/2\le x\le2m`$. Thus at each $`x`$ sum the laws of $`m i+n j`$ with weight $`1/m^2`$ over $`x/2\le m\le2x/a`$, $`m>B`$, $`-m\le n\le0`$, then integrate against $`F`$ with cost $`O_a(1)`$. Each law has uniform unit factors conditional on valuations, by simultaneous multiplication invariance.

5. **Step 5 [uses 4].** For $`X=\lfloor2x/a\rfloor\ge1`$ each individual prime density of the **unweighted** sum over $`1\le m\le X,\ -X\le n\le0`$ is $`O(X^2)`$ relative to Haar. For $`p\le P`$ put $`r=L+v_p(n)`$, $`h=\min(v_p(m),r)`$, using $`v_p(0)=\infty`$. If $`h<r`$ the law is uniform at valuation $`h`$, otherwise uniform on $`p^r\mathbb Z_p`$. At any nonzero $`J`$ the density is at most $`2p^h`$, and on its support $`h=\min(v_p(J),r)`$ is fixed by $`J,n`$. Since $`p^h\mid m`$, the sum over $`m`$ costs at most $`2X`$. For $`p>P`$ the density is at most $`p^{\min(v_p(m),v_p(n))}`$, giving total at most

```math
\sum_{p^e\le X,\ e\ge0}p^e\lfloor X/p^e\rfloor(1+\lfloor X/p^e\rfloor)
  \le4 X^2.
```

Thus each marginal of the weighted law in Step 4 is bounded by a constant depending only on $`a`$ times Haar. Divide by twice a common bound and complete to a coupling by a product of marginal deficits as in Prime Dilations Step 11, now at each $`x`$ with only primes through $`\max(P,X)`$ affected. This proves (3), also with $`B=0`$.

6. **Step 6 [uses 2–5].** Take integers $`P\to\infty`$. For each primitive $`v=(h,k)`$ with $`h>0,\ -h\le k\le0`$ put

```math
D_v=\{\ell\ge1:\ell h\le P,\ \ell|ht+k|<s\}.
```

The expected product of the $`H_{D_v}`$ at their respective states is at most the right side of (3) with $`B=P`$, since a miss of all these tests requires some hit with $`m>P`$. Empty tests use $`H_\varnothing=1`$. We may now replace the rows at $`p>P`$ by independent Haar at additive cost $`\le\sum_{p>P}p^{-2}=o(1)`$ by total variation. Use the displayed state formulas even on the extra nonprimitive rows.

7. **Step 7 [uses 3,6].** For fixed $`P`$ send $`L\to\infty`$, $`\xi\to0`$ and concentrate the coefficients to read only the first basis variable. This bounds the expected product of

```math
H_{D_v}(hs,hi+kj,T_h Z) \tag{4}
```

by the same upper bound. In (4), $`Z`$ is independent Haar, $`j=0`$ through $`P`$, $`i`$ uniform on units there, and $`i,j`$ independently Haar beyond $`P`$. To justify the passage, approximate the finitely many $`H_D`$ on relevant compact sets in $`L^1(dx\,dJ\,dZ)`$ by continuous functions with one common coefficient stage. The approximation costs at most a fixed multiple for fixed $`P`$. Indeed at each $`v`$ the real projection on active events has derivative in $`s`$ at least $`h/2`$ by the formula in Step 3. Multiplication by $`h`$ of the law of $`i`$ costs at most $`h/H`$ in density with $`H=\prod_{p\le P}(1-1/p)`$. Adding $`kj`$ preserves this bound and the coefficient tilt preserves the restricted marginal conditional on ordinary data. For the continuous tests the inputs tend together in the real and finite components, coupling the rows by dropping $`j`$ at the low primes. At the chosen coefficient stage the tilt brings $`R_v z`$ arbitrarily close to $`T_h R_{(1,0)}z`$ for all these $`v`$ simultaneously while $`Z=R_{(1,0)}z`$ is Haar. This gives (4) with the unchanged active sets.

8. **Step 8 [uses 4–7].** Condition on $`s,t,Z`$ and all $`i_p`$ for $`p\le P`$. Write $`G_P=\prod_{p>P}\mathbb Z_p`$. For $`h\le P`$ define $`b_{P,v}(w)`$ on $`G_P`$ as one minus (4) with $`hi+kj`$ replaced by the index with low entries $`h i_p`$ and remaining entries $`h w_p`$. Use zero for $`h>P`$. The expectations of the two tests of [Rough Pencil](LEM_ROUGH_PENCIL.md), now also averaged over the conditioning data, satisfy

```math
\mathbb E\prod_v(1-b_{P,v}(i_{>P}+(k/h)j_{>P}))=o(1),\qquad
  \lim_{B\to\infty}\sup_P\sum_{v:h>B}\mathbb E b_{P,v}(i_{>P})=0. \tag{5}
```

The first assertion uses (6–7) and finiteness of $`\mathcal M`$. For the second use (2) and the union bound over $`\ell\in D_v`$. The mean of a single term is computed using $`F(ms,m i)`$ with $`m=\ell h\le P`$. Apply (4–5) of this proof with real shift zero and $`j=0`$ at low primes. The argument there uses only the marginal computation, valid also with $`r=\infty`$ in Step 5. At high primes $`m`$ is invertible so that $`m i`$ alone is uniform. The resulting bound is (3).

9. **Step 9 [uses 8, LEM_ROUGH_PENCIL].** It follows that

```math
\mathbb E\inf_v(1-b_{P,v}(i_{>P}))=o(1). \tag{6}
```

Otherwise for a subsequence the conditional expected infimum exceeds some $`\delta>0`$ on a set of probability at least $`\delta`$. Choose increasing $`B_j`$ so that the expected tails of (5) are at most $`\delta 2^{-2j-3}`$ for these cuts, uniformly. By Markov we may select conditioning data on this set for each sufficiently large subsequence index, with conditional tails at most $`2^{-j}`$ simultaneously and conditional shifted product expectation tending to zero. This violates Rough Pencil with the distinct rational slopes $`k/h`$ ordered by $`h`$.

10. **Step 10 [uses 2,8–9].** At $`(s,i,Z)`$ draw the entire multiplier array with void law $`H_D`$ and keep $`m\le P`$ only, obtaining a random list $`A`$. Its law does not use $`t`$. For each $`v`$ the conditional probability of no selected $`\ell h`$ with $`\ell\in D_v`$ is exactly $`1-b_{P,v}(i_{>P})`$ by (2). Consequently

```math
\Pr(\|m t\|\ge s\ \forall m\in A)=o(1),
  \qquad                 \mathbb E|A|\ll_a\mathcal M. \tag{7}
```

For the count bound integrate $`\sum_{m\le P} F(ms,mi)`$, as in Step 8. Explicitly the law at $`x`$ is a sum of the laws of $`m i`$ with weights $`1/m`$, $`x\le m\le\min(P,x/a)`$. At $`p\le P`$ a given valuation $`e`$ receives only $`p^e\Vert m`$, so its density relative to the geometric law is bounded by $`2p^e\sum_{p^e\mid m}1/m\ll_a1`$ on this range. At other primes use uniformity. Complete as in Step 5.

11. **Step 11 [uses 7,10].** For fixed $`R`$ and $`\epsilon>0`$ a list of size at most $`R`$ with $`L(A)\ge s+\epsilon`$ misses on a time set of measure at least $`\lceil2/\epsilon\rceil^{-R}`$. Indeed translate a maximizing time by the differences of two independent times whose coordinates modulo one at these speeds lie in the same boxes of side at most $`\epsilon/2`$. Cauchy gives this probability, and the unrestricted difference is uniform. By (7) and Markov, then letting $`R\to\infty`$, the chance of $`L(A)\ge s+\epsilon`$ tends to zero. For fixed $`P`$, $`(s,A)`$ has the limiting horizontal law on actual rough indices in $`[aN,N]`$ with this prefix. This follows from the empirical single-line test for all masks in [horizontal transport](../../archive/legacy/shifted-diagonal/transport.md#1-reading-a-horizontal-index), using the fixed clopen condition $`(i,Q)=1`$ and then averaging out $`Z`$. Boundary equalities in $`s`$ are null since there are finitely many lists. This proves the rough-axis assertion of Step 1. To treat the inner limit superior in that assertion take the further extraction in Step 2 separately for each $`P`$ to realize it. The only inputs in (5) across different $`P`$ were the common tail bound in terms of $`\mathcal M_A`$ and the absolute total variation cost.

12. **Step 12 [uses 10–11, THM_PRIME_DILATIONS].** Take $`a=1/14`$ and the weight of [Prime Dilations Step 9](THM_PRIME_DILATIONS.md). As in its Step 6, finite clearance through twelve moving speeds and Step 11 imply

```math
\liminf_{P\to\infty}\int_a^1 w(s)\sum_{m\le P}\mathbb E_i F(ms,mi)\,ds
\ \ge\ \int_a^1 w(s)\lfloor1/s\rfloor\,ds=\frac{3873307}{5045040}.
```

At fixed $`x`$ the measure from $`s=x/m`$ is exactly the one in Prime Dilations Step 11 truncated to $`m\le P`$. Its individual valuation marginals are dominated by the geometric laws at all $`p\le P`$ by the same computation. Above $`P`$ all multipliers are invertible. Hence for every $`P`$ the integral is at most $`\mathcal M`$, proving (1).
