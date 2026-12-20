# THM_RATIONAL_DILATIONS

[THM_RATIONAL_DILATIONS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_ADELIC_COUPLING, THM_SOLENOID_REALIZATION, THM_TIGHT_DILATIONS].** Take any table of [Solenoid Realization](THM_SOLENOID_REALIZATION.md) with $`p(1)=0`$, raw mass $`\sigma`$ and horizontal profile $`f`$ on $`(0,\infty)\times\mathbb A_f`$. Let $`K=\widehat{\mathbb Z}`$ and for every rational $`\rho>0`$ define the numerator profiles

```math
F_{\rho,b}(x,J)=1_{(J,b)=1} f(\rho x/b,\rho J/b),\qquad
x>0,\ J\in K,\ b\ge1.
```

Write $`\mathcal M_A(F)`$ for the valuation coupling supremum of [Tight Dilations Step 1](THM_TIGHT_DILATIONS.md), over positions in $`A`$. Then

```math
\inf_{\rho\in\mathbb Q_{>0}}\sum_{b\ge1}
\mathcal M_{(0,\infty)}(F_{\rho,b})\ \ge\ c_*=\frac{3873307}{5045040}>\frac34. \tag{1}
```

For each $`\rho`$ the raw integrals sum to $`\sigma`$ by adelic modulus one and the partition into exact denominators. Thus if $`\sigma<c_*`$, in **every** normalization there is a layer whose unit-averaged first profile has interactions between distinct primes in the sense of [Prime Dilations Step 7](THM_PRIME_DILATIONS.md).

2. **Step 2 [uses 1].** It suffices to consider $`\rho=1`$. Indeed realize the table by rationally tight lists at steps $`G_N`$ as in Solenoid Realization. That proof also gives weak convergence of the horizontal measure to $`f`$, by including any finite family of continuous compact tests in its Step 11, then diagonalizing. On a compact aperture only finitely many denominators occur, with the same truncation and first-moment errors. For $`\rho=A/B`$, multiply all speeds by $`B`$ and change step to $`A G_N`$. The new ratios are the old ones divided by $`\rho`$, so rational tightness persists, the new profile is $`f(\rho\cdot)`$, and miss probabilities are unchanged. Apply necessity in Solenoid Realization to the new lists.

3. **Step 3 [uses 1–2].** Write $`F_b=F_{1,b}`$, $`\mathcal M_b=\mathcal M_{(0,\infty)}(F_b)`$ and suppose $`\sum_b\mathcal M_b<\infty`$. All $`\mathcal M_{[R,\infty)}(F_b)`$ tend to zero as $`R\to\infty`$ by Tight Dilations Step 1. For an integral column $`(m,n)=\ell v`$ with primitive $`v`$ and $`\ell>0`$, let $`(x,y)`$ be its real entries, $`J=mi+nj`$, $`W=m w+n\delta`$ its original profinite entries. Thus $`i\delta-jw=1`$. At $`x>0`$, the gate for the bit $`(\ell,b)`$ on line $`v`$ is

```math
|y|< b,\qquad b\mid W,\qquad (J,b)=1. \tag{2}
```

This uses the coprimality support, which includes $`(\ell,b)=1`$ whenever the bit is one. The mean of this bit over the coefficients and array given the frame data is $`F_b(x,J)`$, by reindexing and coefficient Haar.

4. **Step 4 [uses 3, INPUT_FIBER_TILT].** Use [Tight Dilations Step 3](THM_TIGHT_DILATIONS.md) at $`a=1/14`$, with the same independent variables $`s,t,u`$ and small parameters $`P^{-1},L^{-1},\xi`$, thus

```math
y=(mt+n)/s,\qquad x=ms+uy.
```

Again $`i_p`$ is a unit and $`j_p\in p^L\mathbb Z_p`$ through $`P`$, independently uniform, with primitive uniform rows at larger primes. Apply a fixed finite-stage coefficient tilt of bounded density $`H_0`$, retaining the one-line marginals whenever $`m\ne0`$. Also condition the profinite second row given the first so that $`\delta`$ is a unit through some finite $`R>P`$, automatic through $`P`$. These changes are absolutely continuous, so coverage persists.

5. **Step 5 [uses 4].** Given a primitive row $`(i,j)`$, ordinary completions differ by Haar multiples of that row. At $`p^e\Vert b`$ with $`J_p`$ a unit there is exactly one completing parameter modulo $`p^e`$ giving $`p^e\mid W`$. On that completion $`J\delta-jW=m`$. Thus where we imposed a unit $`\delta`$, divisibility is possible only if $`p\nmid m`$. The restriction costs nothing if $`p\mid j`$, otherwise it inflates by $`p/(p-1)`$. In particular beyond the automatic restrictions the probability of the arithmetic part of (2) is at most $`1/b`$ times

```math
\prod_{\substack{p\mid b\\P<p\le R}}
  \frac p{p-1}\,1_{p\nmid m}\,1_{p\nmid J}. \tag{3}
```

Keep the other coprimality requirements when needed. In upper bounds at $`p>P`$ we may now use unrestricted horizontal pairs at an overall cost $`\zeta(2)`$. Each factor of (3) gives either zero, or the **normalized** unit distribution of $`J_p`$, since $`p\nmid m`$ makes $`J_p`$ uniform. Thus each affected marginal separately has density at most two independently of $`b,R`$.

6. **Step 6 [uses 3–5].** For $`m\ne0`$, at each $`b`$ the expected number of hits with $`x\in A`$ is

```math
\ll_a \mathcal M_A(F_b). \tag{4}
```

Indeed at fixed $`u`$ the change to $`x,y`$ costs $`O(1/m^2)`$ as in Tight Dilations Step 4. At each $`x,y`$ fix $`z=|x-uy|`$ and $`X=\lfloor z/a\rfloor`$. The sign of $`m`$ is fixed, $`z\le |m|\le X`$ and for each $`m`$ the possible $`n`$ lie in an interval of length $`|m|\le X`$ since $`s=(x-uy)/m`$ is determined. For the sum over these $`m,n`$ the individual prime densities of the unweighted count are $`O(X^2)`$, as verified in Step 7. The laws are invariant under simultaneous multiplication of $`i,j`$ by units. Thus after the weight $`1/m^2`$ the bound by individual marginals permits completion as in Tight Dilations Step 5 at each $`x,y,u`$. Only finitely many primes are affected there. Integrate against $`F_b`$ and use $`b^{-1}\int_{-b}^b dy=2`$.

7. **Step 7 [uses 5–6].** Suppose $`X\ge1`$. Primes of (3) are done. For other $`p>P`$ bound as in Tight Dilations by summing, over $`p^e\le X`$, the quantities $`p^e(X/p^e)(X/p^e+1)`$. At $`p\le P`$ put $`r=L+v_p(n)`$. The terms with $`v_p(m)<r`$ require $`v_p(m)=v_p(J)`$ at a specified nonzero $`J_p`$, hence cost at most $`2X(X+1)`$ by counting these multiples and all $`n`$. In the remaining terms group by $`r\le v_p(m)`$. For each $`r\ge L`$ with $`p^r\le X`$ the density cost is at most

```math
p^r(X/p^r)(X/p^{r-L}+1)
```

since $`p^{r-L}\mid n`$. This sums to $`O(X^2)`$ as required.

8. **Step 8 [uses 4–5].** For $`m=0`$ one needs $`0<n<b`$ and hence $`b>1`$. Only $`b>R`$ having no prime factor at most $`R`$ can occur. Here bound the coefficient tilt by $`H_0`$, then use (2)–(3). Relative to Haar the density of $`J=n j`$ is at most $`\zeta(2) Q^L n`$ for $`Q=\prod_{p\le P}p`$. The density of $`x=u n/s`$ is at most $`1/(\xi n)`$. Hence the total cost is

```math
\ll H_0 Q^L \xi^{-1} \sum_{b>R}\int F_b,
```

using $`\sum_{0<n<b}1/b\le1`$. Take $`R`$ as large as needed **after fixing every other tilt**.

9. **Step 9 [uses 6–8].** Test only $`1\le m,b\le P`$ with $`\xi P<a/4`$. Negative $`m`$ with $`b\le P`$ cannot contribute. By (4) the cost for nonzero $`m`$ outside the test is

```math
\ll_a E(P),\qquad
E(B)=\sum_{b>B}\mathcal M_b+\sum_b\mathcal M_{[aB/2,\infty)}(F_b)=o(1)
```

since $`x\ge aP/2`$ for $`m>P,b\le P`$. Thus the expected product of the line void probabilities of the test is $`O_a(E(P))+o(1)`$, taking the cost of Step 8 arbitrarily small.

10. **Step 10 [uses 9].** For a primitive $`v=(h,k)`$, $`h>0`$, put

```math
D_v=\{(\ell,b):m=\ell h\le P,\ b\le P,\ (\ell h,b)=1,\
\ell|ht+k|<bs,\ b\mid h r+k\}.
```

Here $`r`$ is uniform modulo $`\operatorname{lcm}(1,\ldots,P)`$, independent of all the other variables below. Write $`H_D(U)`$ for the probability under the table kernel that all the indicated bits are zero. We obtain

```math
\mathbb E\prod_v H_{D_v}(hs,h i+k j,T_h Z)=o(1), \tag{5}
```

where empty sets give one, $`i`$ is unit through $`P`$, $`j=0`$ through $`P`$, and above $`P`$ the two are independent Haar. Also $`Z`$ has independent coefficient Haar law.

11. **Step 11 [uses 4,9–10].** Indeed for $`L`$ sufficiently large $`j`$ vanishes modulo the displayed lcm, $`\delta=i^{-1}`$ there and $`w`$ is uniform there. Set $`r=iw`$ there. Coprimality in (2) is exactly $`(m,b)=1`$, and then $`b\mid W`$ is equivalent to $`b\mid hr+k`$. The test is unaffected by the second row at primes above $`P`$, where one may replace horizontal primitive rows by unrestricted ones at cost $`\le\sum_{p>P}p^{-2}`$. For fixed $`P`$ let $`L`$ increase, $`\xi`$ decrease and the coefficients concentrate as in Tight Dilations Step 7. There are finitely many functions $`H_D`$ to compare: active columns have $`|n|\le2P`$, and $`s\mapsto hs+u(ht+k)/s`$ has derivative at least $`h/2`$ on this test. The same approximation by continuous finite-stage functions applies, with the same marginal bounds. Thus Step 9 passes to (5).

12. **Step 12 [uses 10–11, LEM_ROUGH_PENCIL].** As in Tight Dilations Steps 8–9 condition on $`s,t,Z,r`$ and $`i`$ through $`P`$. The complement of each factor in (5) is a function of $`i_{>P}+(k/h) j_{>P}`$ alone since $`h\le P`$ whenever needed. The expected weight tails are uniformly small with slopes ordered by $`\max(h,|k|)`$. Indeed for $`\max(h,|k|)>2B`$ each tested bit needs $`m>B`$ or $`b>B`$. The same proof of (4) bounds the sum of their means by $`O_a(E(B))`$, using the union bound in each void test. Here take $`u=0`$, $`j=0`$ at low primes and $`Z`$ Haar. Conditional on the remaining data, the uniform $`r`$ pays $`1/b`$ for each bit since $`h`$ is a unit modulo $`b`$. Every high prime is unrestricted. The same argument in Step 7 now uses $`v_p(m)=v_p(J)`$ alone at low primes. By the conditional application of Rough Pencil in Tight Dilations Step 9, the expected infimum in (5), replacing product by infimum and dropping $`k j`$, tends to zero.

13. **Step 13 [uses 12].** Draw one array at $`(s,i,Z)`$ independently of $`r,t`$. Clear denominators with $`D=\operatorname{lcm}(1,\ldots,P)`$. Form the finite list of positive integers $`mD/b`$ for the selected bits $`B_{m,b}`$ with $`1\le m,b\le P`$. They are distinct since $`i`$ is a unit through $`P`$ and the support requires $`(m,b)=1`$. The time $`\theta=(t-r)/D\bmod1`$ is uniform and independent of the list conditional on $`s`$. A bit $`(\ell,b)`$ in $`D_v`$ with $`m=\ell h`$ and $`B_{m,b}=1`$ hits at this time:

```math
\|(mD/b)\theta\|\le |mt+\ell k|/b<s.
```

By table consistency the probability of no such selected bit from that $`v`$, given all data except the array, equals $`H_{D_v}(hs,h i,T_h Z)`$. The probability of missing the list is bounded by the expected infimum in Step 12, hence is $`o(1)`$.

14. **Step 14 [uses 13, THM_PRIME_DILATIONS].** By the argument of Tight Dilations Steps 11–12 the weight $`w_*`$ of Prime Dilations Step 9 gives

```math
c_*\ \le\
  \liminf_{P\to\infty}\int_{1/14}^1 w_*(s)
\sum_{1\le m,b\le P}\mathbb E_i F_b(ms,mi)\,ds
\ \le\ \sum_b\mathcal M_b.
```

For the first inequality only lists with too few speeds matter, so the Cauchy lower estimate for the missed probability is needed just at bounded cardinalities. The second applies the marginal completion in Tight Dilations Step 12 separately at each $`b`$. This proves (1).

15. **Step 15 [uses 1, THM_ADELIC_FRONTIER].** Thus if any unrestricted sequence of $`k\to\infty`$ positive integer speeds has $`\liminf kL(V)\le3/4`$, some zero-miss table of mass $`\sigma\le3/4`$ has the interaction obstruction in Step 1 simultaneously for all $`\rho`$. Indeed on a subsequence choose integer $`N<1/L(V)`$ within one of $`1/L(V)`$, giving exact coverage at radius $`1/N`$, eventually $`k\le N`$ and $`\limsup k/N\le3/4`$. Thus the unrestricted mass infimum in [Frontier](THM_ADELIC_FRONTIER.md) at $`\lambda=1`$ is at most $`3/4`$. Solenoid Realization supplies the minimizing table. This implication leaves the multi-prime case open.
