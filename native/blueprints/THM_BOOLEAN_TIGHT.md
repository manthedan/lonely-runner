# THM_BOOLEAN_TIGHT

[THM_BOOLEAN_TIGHT](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses THM_SOLENOID_REALIZATION, OBJ_APERTURE_GATES].** Consider a [Solenoid Realization](THM_SOLENOID_REALIZATION.md) table of finite raw mass $`\sigma\le1`$, with $`p(1)=0`$, profile $`f`$ and effective count $`\kappa`$. Use $`U=(x,J,Z)`$ and $`dU`$ from there. In an array $`S`$ sampled from $`P_U`$ keep the selected pairs $`(\ell,b)`$, then remove those dominated by a different selected $`(\ell',b')`$ in the sense

```math
b'\mid b,\qquad \ell'/b'\le\ell/b. \tag{1}
```

Write $`A_T(S)`$ for the remaining pairs with $`\ell/b\le T`$ and $`A_{<1}`$ for those with $`\ell/b<1`$. Each discarded pair has a remaining dominator since only finitely many pairs can dominate a given pair. A dominator hits whenever the dominated pair hits. All these tests are measurable by countability.

2. **Step 2 [uses 1]. Theorem.** Suppose for each finite $`C,T>0`$ that

```math
|A_T(S)|<\infty\quad(dU\,dP_U)\text{-a.e.},\qquad
\int_{x\le C}\mathbb E|A_{<1}(S)|\,dU<\infty. \tag{2}
```

For every $`\epsilon>0`$ there is **one deterministic table** on an enlarged coefficient tower with zero miss at radius one and

```math
f'\ge f,\qquad \sigma'\le\sigma+\epsilon,\qquad
\kappa\le\kappa'\le\kappa+\epsilon. \tag{3}
```

A deterministic table has measurable indicators $`D_b(U)`$ and all bits given by $`D_b(\ell U)`$, without independent line sampling. In (3) the new table is allowed the indicated enlarged mass. If the original has only $`b=1`$, the new one does too. This is an almost-sure statement at the original radius, with no strict all-frame assertion.

3. **Step 3 [uses 1–2].** Fixed finite denominator support works at arbitrary tight height: only the least selected $`\ell`$ per $`b`$ can remain. In particular this applies to every zero-miss table from tight integer grids. More generally **any positive denominator moment suffices**, with no height moment. Put $`F_b(U)=P_U(B_{1,b}=1)`$ and $`\sigma_b=\int F_b\,dU`$. Suppose $`\sum_b b^\tau\sigma_b<\infty`$ for some $`\tau>0`$. At fixed $`C,T`$ substitution gives

```math
\int_{x\le C}\sum_{\ell\le T b} P_U(B_{\ell,b}=1)\,dU
  \le\int_{x\le CTb}F_b(U)\sum_{\ell\le Tb}1_{\ell\mid J}\,dU,
```

since multiplying $`U`$ by $`\ell`$ sends its measure to the restriction to $`J\in\ell K`$. For each fixed integer $`k\ge2`$ the $`k`$th moment of this divisor sum over Haar $`J`$ is $`O_{T,k}(b)`$. Indeed group tuples by lcm $`n\le (Tb)^k`$, paying $`1/n`$ for at most $`d(n)^k`$ tuples, with $`d`$ the ordinary divisor function. Use $`d(n)^k\ll_k n^{1/k}`$ by absorbing the prime-power factors $`(e+1)^k\le p^{e/k}`$ except at finitely many primes with bounded loss there. Hence Hölder bounds the right side by $`O_{C,T,k}(\sigma_b^{1-1/k}b^{2/k})`$. This sums over $`b`$ by another Hölder when $`k>1+3/\tau`$, since $`\sum_b b^{2-(k-1)\tau}<\infty`$. This even gives local integrability for every fixed $`A_T`$.

4. **Step 4 [uses 1]. Compressing small vertical coordinates.** For constants $`0<\delta<C`$, let $`L\to\infty`$. The Haar mass in $`K`$ of

```math
E_L=\{J:m\mid J\ \text{for some integer }L/C\le m\le L/\delta+1\}
```

tends to zero. To see this put $`H=\sum_{p\le L^{1/4}}1/p\to\infty`$ over primes, and let $`\omega`$ count these distinct prime divisors. Divergence follows by comparing the partial Euler product with the harmonic sum. On Haar $`J`$ the mean of $`\omega`$ is $`H`$ and the variance at most $`H`$. On a uniform integer $`m`$ in the displayed range the mean is $`H+o(1)`$ and variance at most $`H+o(1)`$, by counting divisibility by one prime or two distinct primes with probability error $`O_{\delta,C}(1/L)`$. For Haar $`J'`$ independent of $`m`$, the expected number of common such divisors is bounded by $`\sum_p1/p^2+o(1)`$. Hence $`\omega(mJ')>3H/2`$ with probability tending to one, by Chebyshev and Markov. But for $`J`$ in $`E_L`$ with $`\omega(J)\le3H/2`$, a union bound costs

```math
\sum_m m^{-1}\Pr_{J'}(\omega(mJ')\le3H/2)=o(1),
```

since $`1/m\le C/L`$. The other $`J`$ have Haar probability $`o(1)`$.

5. **Step 5 [uses 4].** Thus for any $`C>0,\eta>0`$ we can buy a deterministic set of first bits ($`b=1`$) at cost below $`\eta`$ covering the following test **simultaneously for all** $`U`$ with $`0<x\le C`$ and real $`Y`$:

```math
|Y|<1/T\quad\Longrightarrow\quad
D_1(mU)=1,\ |mY|<1\quad\text{for some }m\ge1. \tag{4}
```

Here $`T\ge1`$ depends only on $`C,\eta`$. Buy the interval $`0<x<\delta`$ with $`\delta<\min(C,\eta/2)`$, and $`L\le x\le L+C,\ J\in E_L`$ with $`L`$ sufficiently large. Take $`T=L/\delta+1`$. For $`x\ge\delta`$ use $`m=\lceil L/x\rceil`$, and for smaller $`x`$ use one.

6. **Step 6 [uses THM_SOLENOID_PURIFICATION].** Pull the table back to the enlarged inverse limit of [Purification Steps 3–4](THM_SOLENOID_PURIFICATION.md). This gives invertible $`T_m`$ and a supplementary linear circle available as a uniform seed, independent of the original data. Write $`U`$ also for the enlarged point. For each integer $`A\ge1`$ put $`d=\prod_{p\le A}p^{\nu_p(J)}`$ (finite almost surely). At $`U/d`$ read the original array kernel using the extra circle at that point to make a measurable sample $`S^0`$, by the same sampling function everywhere. Define $`S^A(U)`$ to be $`(S^0_{d\ell,b})_{\ell,b}`$. Conditional on the original $`U`$ this has law $`P_U`$ by reindexing. Indeed the extra tower is independent and Haar even after inverse substitution. All substitutions and divisions restricted to their domains preserve null sets.

7. **Step 7 [uses 6].** In particular

```math
S^A(\ell U)_{1,b}=S^A(U)_{\ell,b}
  \qquad(1\le\ell\le A,\ b\ge1). \tag{5}
```

This uses $`d(\ell J)=\ell d(J)`$ and hence exactly the same sampled array at the divided input. For a primitive line in the ordinary frame the law in Step 6 holds conditional on the frame and **all original joint coefficients**, since restriction of the independent supplementary tower along this line is Haar. The assertions hold simultaneously on the countably many lines by their absolutely continuous input laws.

8. **Step 8 [uses 1,6–7].** Fix $`\eta>0`$ small compared with $`\epsilon`$. For original radius-one tests choose $`A_*`$ so that the expected count of raw hits with $`\ell>A_*`$ is below $`\eta`$, by finite total expectation $`2\sigma`$. Set $`X_0=0`$ and choose $`X_1\ge1`$ so the first-bit mass in $`x>X_1`$ is below $`\eta`$. At step $`i\ge0`$ let $`I_i=(X_i,X_{i+1}]`$ and $`\eta_i=2^{-i-1}\eta`$. Apply Step 5 at $`C=X_{i+1}`$ with budget $`\eta_i`$, obtaining $`T_i`$. Then choose an integer $`A_i\ge A_*`$ so large that on $`x\in I_i`$

```math
\int_{x\in I_i}\mathbb E\!\left[
  1_{\{\exists(\ell,b)\in A_{T_i}(S):\ell>A_i\}}
  +\#\{(\ell,b)\in A_{<1}(S):\ell>A_i\}
\right]dU <\eta_i. \tag{6}
```

This follows by (2) and dominated convergence. Set $`X_{i+2}\ge\max(2,A_i)X_{i+1}`$. The successive choices therefore specify intervals covering the full axis.

9. **Step 9 [uses 5–8].** Use the union of these deterministic purchases for every $`i`$:
   * Buy all the bits from Step 5.
   * On $`X_i<x\le X_{i+2}`$ buy all first bits $`S^{A_i}(U)_{1,b}`$.
   * For $`x\in I_i`$ use $`S=S^{A_i}(U)`$. Buy $`D_1(U)`$ on the event in the indicator of (6). Also for every counted pair in (6) buy $`D_b(U)`$. This is legal since a selected $`(\ell,b)`$ implies $`(J,b)=1`$.

   The indicator at each $`(U,b)`$ is the OR of the corresponding purchases. The middle purchases count every position once and only the tail $`x>X_1`$ twice. They give $`f'\ge f`$ by conditional marginals and cost at most $`\sigma+\eta`$. By (6) and the Step 5 budget the entire cost is at most $`\sigma+3\eta`$.

10. **Step 10 [uses 7–9].** For each primitive line of input $`U`$ and $`x\in I_i`$ compare the hit of the new table with that of $`S^{A_i}(U)`$ on the same line. If the latter hits, take an undominated hit $`(\ell,b)`$. If $`\ell/b>T_i`$, then $`|Y|<1/T_i`$ and (4) applies. If $`\ell\le A_i`$, then $`\ell x\in(X_i,X_{i+2}]`$ and (5) gives the hit. Otherwise for $`\ell/b\ge1`$ we have $`|Y|<1`$ and the indicator in (6) paid for the primitive gate. For $`\ell/b<1`$ we have $`|Y|<b`$ and $`b\mid W`$, and (6) paid for this denominator at the primitive input. Thus the new hit indicator dominates the comparison hit, line by line.

11. **Step 11 [uses 7–10, THM_SOLENOID_REALIZATION].** Given the ordinary frame and the original joint coefficients, the sum of the original line hit probabilities is finite almost surely by the raw mean. Their independent conditional sampling has void probability zero. Thus some line has conditional hit probability one. The comparison arrays have these same individual conditional laws, so without requiring their independence some comparison line hits almost surely. This proves zero miss by Step 10. The mean comparison line count is $`2\kappa`$. An additional hit line needs a new raw hit outside the shared comparison hits with $`\ell\le A_*`$, which are retained by (5). The latter have mean at least $`2\sigma-\eta`$. Hence

```math
0\le2\kappa'-2\kappa
  \le2\sigma'-(2\sigma-\eta)\le7\eta.
```

Take $`0<\eta<\epsilon/4`$. This proves (3).

12. **Step 12 [uses 4]. Limitation.** Finiteness of $`\sigma`$ alone does not imply (2). Take a sequence $`L_j>2`$ diverging sufficiently fast, using $`\delta=1,\ C=2`$ in Step 4. At distinct primes $`b_j>2L_j`$ buy the first bit only on $`x'\in[L_j,L_j+2],\ J'\in E_{L_j},\ b_j\nmid J'`$. Define all other bits by substitution. The total mass can be arbitrarily small by Step 4. Yet for every $`1\le x\le2`$ and almost every $`J`$, all sufficiently large $`j`$ have a selected bit at $`\ell=\lceil L_j/x\rceil<b_j`$ since $`\sum_j1/b_j<\infty`$. The least selected index at each such $`b_j`$ is undominated since only distinct prime denominators occur. This is a table illustrating the limitation of the sufficient condition without assuming zero miss.

13. **Step 13 [uses 4–12]. Finite checks.** The [oracle](../oracle.py) tests the lcm moment expansion, the division identity in (5), all subsets of the coprime pairs in $`[1,4]^2`$ with three cutoffs and all $`W\bmod12`$, the common support in (4) and Step 12 at four scales, and all overlap and retention counts on a rational mesh in six adjacent bands.
