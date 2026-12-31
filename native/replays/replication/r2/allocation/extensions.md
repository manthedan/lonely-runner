# Exact small choices and limiting primes

These steps continue the [earlier argument](blueprint.md) and have no independent review.

## New extension I — exact choices at small m (unaudited)

**14. Statement [2–9].** Let $`p_1=3,p_2=5,\ldots`$ be the odd primes, $`q=p_{m+1},\ A=A_2(m)`$. In either free-Q problem assume

```math
m q^2\log N=o(NA).
```

This includes $`m=o(N^{1/3}/(\log N)^{4/3})`$ by step 9. Eventually the infimum is attained, and **every** minimizing set of fractions has exactly one $`a_p/p`$ for each $`p=p_1,\ldots,p_m`$, with $`a_p`$ even and $`2\le a_p<2p`$. The numerators can still change the answer. For each fixed m the entire collection of minimizing fraction sets is eventually periodic in N. For $`m=2`$ steps 19–22 give the unique eventual choice for each N.

**15. A uniform gap [4,14].** Call a prime through $`p_m`$ on this odd list fulfilled if it occurs with such an even numerator below $`2p`$. Let k be the number unfulfilled, r the number absent as denominators among the small even-numerator rows of step 4 before activation, $`k_z`$ the number absent after activation. Then $`k_z\ge r,\ k\ge r`$, and $`k_z=k`$ on $`1/2-1/(2(p_m+1))<z<1/2`$. All fulfilled rows are small eventually. Select one prime above $`p_m`$ from each such small row having a large prime factor. At most r rows require this, since at least $`m-r`$ rows are already single primes through $`p_m`$.
Avoid these selected large primes. Among the first m odd primes, allow none to divide, or allow just one missing from the active singleton tests to divide with valuation exactly one. Each such outcome avoids every active b. We can extend the uniform integer modulus to include all required primes and their squares. The relative mass of valuation exactly one compared to zero at p is $`1/p`$. Therefore

```math
P_z/A\ \ge\ (1-1/q)^r(1+\sum_{p\ {\mathrm{absent\ at}}\ z}1/p)
\ \ge\ 1+\frac{r}{6q^2}+\frac{k_z-r}{2p_m}.
```

Indeed the r smallest possible reciprocal payments sum to at least $`\sum_{i=1}^r1/(q-2i)\ge r/q+r(r+1)/q^2`$. In $`(1-1/q)^{-r}`$, for $`r\ge1`$ the ratios after the quadratic term are at most $`(r+2)/(3q)\le1/4`$. Thus the tail starting at that term is at most $`2r(r+1)/(3q^2)`$, and $`(1-1/q)^r\ge1/2`$. The case $`r=0`$ is direct.

**16. Exchange [3–6,15].** Integrate over the actual center. At least $`1/(4q)`$ of the z interval in step 15 remains even for even N, since $`q=o(N)`$. The central length exceeds $`CA`$ by at least $`c kA/(Nq^2)-9k/N^2`$ for an absolute $`c>0`$. Only k rows can be discarded after keeping one fulfilled row per fulfilled prime.
Over **all** upper cells each single row costs $`O(m\log N/N^2)`$. Start the bands in step 6 at $`m+1-D`$, giving $`O(N^{-2}\sum_D D/(m+1-D))`$ for nonzero f. For zero f, pay the harmonic whole-order bound $`O(m\log N/N^2)`$ once and the repetition bound for all other orders. Replace the k spare rows by $`2/p`$ for the missing primes. Compare lifts modulo a common multiple of the old and new Q, which preserves normalized lengths. The new center has exactly length $`CA`$ and the upper increase is at most the total cost of removed rows. By step 14 this is a strict improvement whenever $`k>0`$. The finite remaining choices all occur with $`Q=\prod_{j\le m}p_j`$, proving attainment.

**17. Eventual periodicity [5,14–16].** Fix m and a surviving choice. Its length equals $`CA+T`$ minus the further loss on upper cells. For each row this loss is supported on bounded nonzero integers f of step 6, since $`s>a_p`$ eventually. Thus $`fu=a_p+\ell s`$ with $`\ell`$ bounded. There are only finitely many affine rational possibilities for u at each D. Integrality, the range of u and the condition $`(u,s)=1`$ are eventually periodic, since the gcd divides $`a_p`$. Coincidences of two possibilities eventually stabilize. Count each admissible cell once.
On any candidate cell check every row with the same finite list of f congruences and also speed $`N-1`$, where $`fu\equiv D-1\bmod s,\ |f|\le1+D`$. Each congruence is an equality with one of finitely many multiples of s. Its test interval is $`|f+a z|\le sb/N`$ for the corresponding a,b. These endpoints and the cell's are rational functions of N. Their ordering stabilizes on each residue class after refining by the finitely many integrality periods. For large N each row in contact hits one residue modulo its own prime, so the survival fraction multiplies, independently of h. The test for $`N-1`$ simply removes its interval.
Consequently the loss is eventually a rational function on each class, even though T need not be. Comparing the finitely many losses gives eventual periodicity of the exact argmin, including all ties.

**18. Second-order formula [5,17].** For fixed m put $`d=D-1,\ J_u=\{p:u\mid a_p,\ a_p/u<p\}`$, and $`r_{D,u}=D`$ if $`u\nmid d`$, $`r_{D,u}=d-u`$ otherwise. Then the minimum equals

```math
CA+T-\frac1{N^2}\max_{(a_p)}\ \sum_{D=2}^m
\sum_{\substack{u\ge m+1-D,\ (u,N-D)=1\\ J_u\ne\varnothing}}
  \frac{2r_{D,u}}u\left(1-\prod_{p\in J_u}(1-1/p)\right)+O_m(N^{-3}).
```

Reflect to $`u\le v`$. By step 17 only bounded u and $`u\gg_m N`$ can contribute. There are boundedly many of the latter, each of length $`O_m(N^{-3})`$. For fixed u and sufficiently large N, $`y=(1+O_m(1/N))/N`$ in step 5, so $`x=a_0/u+y/u`$ has exactly the contacts $`J_u`$, with equality $`a_p/u=p`$ impossible. If $`u\nmid d`$, the whole cell passes $`N-1`$. Otherwise the signed error times N varies linearly from $`-1/u`$ to $`d/u+(1+d/u)D/v`$ by step 5. The fraction passing is $`(d-u)/D+O_m(1/N)`$. This includes the short cells dropped in B4. **Finite objection.** My initial test applied $`J_u`$ prematurely. At $`N=152,m=4`$, take $`2/3,4/5,12/7,20/11`$ and $`Q=1155`$. At $`s=150,u=17`$, $`f=10`$ gives $`fu=20+s`$. Thus 11 contributes despite $`17\nmid20`$. Step 17 handles this and the corrected test records it.

**19. Exact two-row calculation [14–18].** Write $`s=N-2`$, fractions $`a/3,c/5`$ with $`a=2,4`$ and $`c=2,4,6,8`$. For $`N\ge26`$ within these eight choices, take $`1\le u<s/2,\ (u,s)=1,\ h=u^{-1}\bmod s`$. The reflected mass after testing $`N-1`$ is $`L_1=8/[N(N-3)(N-1)]`$ and $`L_u=4/[Nu(s-u)]`$ otherwise. Indeed the first cell retains $`(N+1)/(N(N-1))<x<(N-1)/(N(N-3))`$. A row $`b'/p`$ contributes a full-cell contact iff the absolute least residue of $`b'h\bmod s`$ is less than p. For $`u\ge2`$, $`|f|\le p-2p/N+b'/N<p`$, while at $`u=1`$ the only possible residue is $`b'`$, never p. Conversely $`|f|\le p-1`$ suffices by $`N\ge2p+2b'`$. Multiply the avoidance factors as in step 17.

**20. Odd s [18–19].** At second order only $`u=2,3,4,6,8`$ can matter, with weights $`4/u`$ if coprime to s. Choosing $`a=4`$ improves over 2 at $`u=4`$ regardless of c. Given $`a=4`$, beyond the common $`u=2`$ and the charge by 3 at $`u=4`$, the extra losses for $`c=2,4,6,8`$ in that order are $`0,2/15,(2/5)\mathbf1_{3\nmid s},7/30`$. Thus the unique optimum eventually has $`c=6`$ when $`3\nmid s`$, otherwise $`c=8`$.

**21. Even s [19].** Set $`k=s/2`$. A row $`2i/p`$ hits exactly at odd $`u<k,\ (u,k)=1`$ satisfying $`ju\equiv\pm i\bmod k`$, with $`j=1`$ for 3 and $`j=1,2`$ for 5. For 3 the choices $`a=2,4`$ yield respectively $`\{1,k-1\},\varnothing`$ for even k, or $`\{1\},\{k-2\}`$ for odd k. As $`N^3L_1\to8,\ N^3L_{k-O(1)}\to16`$, even discounting overlap by $`4/5`$, the winner is $`a=2`$ for even k and 4 for odd k.
If $`3\nmid k`$, $`c=6`$ wins by its order $`N^{-2}`$ hit at $`u=3`$. Otherwise it hits nowhere. For $`c=2,4,8`$, respectively, summing the above congruences gives the following limiting $`N^3`$-weighted additional losses **before** the factor $`1/5`$, discounting overlap by $`2/3`$. Besides 1 and $`k-O(1)`$ only $`k/2+O(1)`$ occurs, of limiting weight $`64/3`$.
For odd k the three sums are $`88/3,56/3,80/3`$. For $`4\mid k`$ they are $`16,176/3,0`$. For $`k\equiv2\bmod4`$ they are $`16,16,128/3`$. Thus when $`3\mid k`$ choose $`c=2,4,8`$ respectively in these three cases. The strict gaps prove eventual uniqueness.

**22. REJECT an exact greedy rule [8,19].** For $`m=2`$ and sufficiently large odd N, B2 chooses $`2/3,2/5`$ since the remaining upper weight is $`O(\log N/N^2)`$. Hold $`Q=15`$ fixed. Replacing speed 10 by 20 while keeping 6 yields

```math
p_N(15W\cup\{10,6\})-p_N(15W\cup\{20,6\})
  =\frac1{3N(N-6)}-\frac{32}{15N(N-3)(N-1)}>0.
```

For these particular rows the argument of step 19 already works at odd $`N\ge17`$, since $`2p+2b'\le14`$ and all numerators are at most 4. For 3 the contacts $`\{1,2\}`$ become $`\{2,4\}`$ by step 19, and 5 hits 1 but misses 4. At $`N=101`$ this difference is $`383/11753875`$. Moreover $`M-p_N(V_{\mathrm{greedy}})\ge14/[15N(N-4)]-L_1`$ by the common loss at $`u=2`$. Thus neither the error for the minimum nor the regret of the prescribed construction is uniformly $`o(m^2/N^2)`$. At $`N=16,m=2`$ with odd Q, $`3W\cup\{4,17\}`$ gives $`116489/5250960<M=637/23760<1709/61776`$ for the greedy race $`3W\cup\{2,14\}`$.

## New extension II — which primes matter in the limit? (unaudited)

**23. Only three upper primes [10,12].** Work with all primes or all odd primes. Let

```math
\beta_p=p^{-1}\prod_{r<p,\ r\ {\mathrm{allowed}}}(1-1/r),\qquad
H(z)=\mathbb E\#\{p:Z_p>z\}.
```

On $`p\notin\mathcal D`$, $`Z_p=X\beta_p T_p`$, where $`T_p`$ multiplies the marked-prime factors **except** the earlier allowed ones. Indeed each earlier allowed prime has been paid exactly once, either in Y or in preceding savings. This also bounds $`g_{s,p}\le\beta_p`$ deterministically. For $`z>0`$ only finitely many terms can contribute. Conditional on the marks, X is uniform. Thus H is continuous for $`z>0`$ and strictly decreasing up to the first ceiling, since $`T_p`$ can be arbitrarily close to one with positive probability (exclude finitely many marks and bound the remaining expected log loss). The derivative in step 12 of the function being minimized is $`1-H(z)`$ for $`0<z<1`$.

**24. Exact brackets [23].** Write $`b_3,b_4`$ for the third and fourth ceilings. At $`b_3`$, bounding $`T_p\le1`$ gives $`H(b_3)\le\sum_{p\ {\mathrm{earlier}}}(1-1/p)(1-b_3/\beta_p)`$, namely $`5/6`$ for all primes and $`6/7`$ for odd. At $`b_4`$ condition on p unmarked. For the product of marked factors strictly above p, the expected inverse is
$`\prod_{r>p}(1+1/[r(r-1)])\le K_p`$.
Here $`K_2=2`$ by summing $`1/[n(n-1)]`$ over $`n\ge3`$ and bounding the product by the geometric series. For odd p use $`h=(p+1)/2,\ K_p=(1-(1/h+1/h^2)/4)^{-1}`$, by summing over odd $`n=2j+1,\ j\ge h`$.
Thus each of the first three contributes at least $`(1-1/p)(1-b_4K_p/\beta_p)_+`$, by convexity. For odd-only rules average this bound with its version doubling $`K_p`$ since 2 is independently marked half the time. The sums are $`649/546,189125/177177`$, respectively, both greater than one.
Hence the unique threshold $`\lambda`$ satisfies $`b_4<\lambda<b_3`$. Only $`\{2,3,5\}`$ or $`\{3,5,7\}`$, respectively, contribute to upper savings, each on positive measure. For $`m\ge N^{1/3}`$ the finite upper-only optimization in step 8 also uses only these three eventually. Indeed step 7 perturbs each scaled score by $`O(1/R)`$ uniformly. More than m scores eventually exceed $`(b_4+\lambda)/2`$ by step 10, and none there can use a fourth or later prime. All primes still enter Y. No such truncation is valid for the center.

**25. Rigidity [7–8,12,23–24].** Assume $`m\ge N^{1/3},\ m=o(N)`$. Define slots $`E_s=\{p:g_{s,p}>\lambda,\ p\nmid s\}`$ among allowed primes. For a sequence of actual lists,

```math
U=(\kappa+o(1))B
  \quad\Longleftrightarrow\quad
\text{for every }\epsilon>0,\ \text{all but }o(m)\text{ slots have rows }a/b=st/p,\quad
b=p,\quad 1\le t\le(N/m)^\epsilon\text{ integral}.
```

Here rows are reduced as in step 2. The slot count is $`m+o(m)`$ by steps 10 and 24 and continuity at $`\lambda>0`$. For $`0<\epsilon<1`$ a qualifying row serves a single order by step 6. When $`C=o(B)`$ this also characterizes asymptotic minimizers of the full race.

**26. Proof [25].** Assign rows as in step 6, and let $`J_s`$ be the first $`n_s`$ eligible primes for the assigned upper count, with no padding. Write $`P_s(\theta)=F_s(e^{R\theta})`$. Comparing the scaled loss with the threshold bound in step 12 gives a sum of nonnegative terms

```math
\lambda(m-\sum_s n_s)+
  \sum_s\sum_{p\in E_s\triangle J_s}|g_{s,p}-\lambda|
  +\sum_s X_sY_s\left(\int_0^1P_s(\theta)\,d\theta-A_s(n_s)\right).
```

Divided by m this equals $`(U/B-\kappa)/2+o(1)`$, by telescoping the chosen prime savings and step 7. If the full sum is $`o(m)`$, the symmetric differences total $`o(m)`$ in count. Indeed only finitely many primes have ceilings above $`\lambda/2`$, and their limiting scores have no atom at $`\lambda`$, so take a shrinking neighborhood after the limit.
On orders $`E_s=J_s\ne\varnothing`$, $`X_sY_s\ge\lambda`$ and the primes are at most 7. Any denominator multiset other than these exact primes gives a uniformly positive gap above $`A_s(n_s)`$, even with every test imposed everywhere. Selecting prime factors as in step 8 gives a strict gap unless every selection yields exactly those distinct primes. The gap is uniform since replacing a required prime by even the next possible larger prime or using fewer distinct factors costs a fixed positive amount for these finitely many prefixes. If every selection agrees, the denominators are powers of distinct required primes and any higher power gives a fixed gap by independence. Finally $`t>(N/m)^\epsilon`$ loses a required test throughout $`0\le\theta\le\epsilon/2`$ eventually for $`0<\epsilon<1`$. This proves necessity. Conversely matching the slots with such small t realizes all their savings on $`[\epsilon,1]`$ except for $`o(m)`$ slots. Let $`\epsilon\downarrow0`$ and use step 12.

**27. Prescribed modulus [8,12,24–26].** Take any $`Q=Q_N\ge2`$ allowed under the chosen parity rule, with $`\mathcal S=\{p:p\mid Q\}`$. Let $`A_{s,Q}(j)`$ be step 8 with primes restricted to $`\mathcal S`$, stopping at exhaustion. For the upper minimum $`m\ge N^{1/3}`$ the constant is $`\kappa_{\mathcal S}`$ of step 12 with this prime set. The approximation is uniform in Q, by the $`1/H`$ truncation and finiteness of all subsets of primes through H. Empty upper slots can be filled by distinct reduced fractions with any denominator $`b>1`$ dividing Q. The constant is at least the free one by restriction.
It matches the free upper law to $`o(1)`$ **iff eventually** all three stated primes divide Q, relative to the chosen parity rule. Indeed each occurs in a positive proportion of the required slots, so step 25 forces this. Conversely restricting to the first three leaves H unchanged above $`b_4`$, hence the same minimum by convexity. In particular allowing 2 strictly decreases the free upper constant.

**28. Primitive center [4,8].** Denote the central factor by $`A^*=A_{2,Q}(m)`$ without primitivity. If primitivity is required use instead the smaller of

```math
A_{2,Q}(m-1),\qquad
\prod_{i<m}(1-1/r_i)\left(1-\frac1{\prod_{i\ge m} r_i}\right)
```

where the second option is included only for odd Q with at least m distinct primes, and $`r_i`$ are all the maximal prime powers of Q sorted increasingly. These factors optimize the ideal tests imposing every odd denominator on the center. The actual central infimum differs by $`O(m/N^2)`$ at most.
Indeed primitivity means $`{\mathrm{lcm}}(b_i)=Q`$ since the gcd of the list is $`Q/{\mathrm{lcm}}(b_i)`$. If any b is even it is inert in the ideal tests. If two odd denominators share a prime, choose it for both in step 8. Either way avoidance is at least the first option. This bound is attainable or better by the first $`m-1`$ eligible odd prime tests (or all available), plus $`1/Q`$ and distinct fillers if needed. In the remaining case the b partition the maximal prime powers into m groups. To minimize $`\prod(1-1/b)`$, isolate the smallest prime power into a singleton and move its companions to another group, then iterate. For fixed product of two groups this increases their sum or keeps it fixed, decreasing or preserving avoidance. All resulting odd tests can use $`a=2`$, so these hits occur throughout the center even for large b. The lower error follows by step 4 since imposing all odd b can only decrease the predicted survival.
At $`m=2,\ Q=45,75,105`$, the first option, the second, and the second win respectively, giving $`2/3,16/25,68/105`$ instead of $`8/15`$ without primitivity.

**29. Full formula [13,27–28].** For either convention on primitivity, uniformly in prescribed Q,

```math
\inf p_N(V)\sim C A^*+\kappa_{\mathcal S}B.
```

For small m use step 28 and $`B=o(C A^*)`$ when $`m<N^{1/3}`$. Otherwise use step 13, reserving one more slot for $`1/Q`$ if needed and using only the available odd central primes. The omitted reciprocal tail is bounded by the free tail indexed from k to m because restricting primes only increases the j-th prime. Thus $`A_{2,Q}(k)/A_{2,Q}(m)=1+o(1)`$, and $`A^*`$ is sandwiched between them. Use any required fillers of distinct small odd numerators coprime to one fixed prime dividing Q, possible below $`4m+5`$. They do not collide with the chosen upper or even central numerators.

**30. Sign of the sharp error [4,6,11,27–29].** With the same conventions, the suprema of $`p_N(V)/p_N(W)-I`$ and its negative, respectively, are
$`\rho(1-A^*)+o(1)`$ and $`\rho(1-\kappa_{\mathcal S}/c_0)+o(1)`$.
For $`m<N^{1/3}`$ both vanish to this precision. Otherwise bound $`A^*\le I\le1`$ by step 28 and $`(\kappa_{\mathcal S}+o(1))B\le U\le T`$. To attain the first, use $`2/p`$ on up to the first m odd prime divisors of Q (reserve one slot if primitive), then the fillers of step 29. Primes omitted by the $`N/8`$ cutoff cost at most $`8m/N`$ in I, and no upper orders are assigned. For the second, optimize the upper region only and use the same fillers. Then $`I=1`$.
For $`Q=2`$, $`A^*=1`$ and $`\kappa_{\{2\}}=2c_0/3`$, since the sole eligible saving occurs when 2 is unmarked and $`\mathbb E[Y\mathbf1_{2\notin\mathcal D}]=2c_0/3`$. Thus the sharp error has the opposite sign from the free odd-Q construction. At $`N=64,m=7,Q=2`$ the actual additions $`57,59,61,1,3,5,7`$ give $`I=1`$ and ratio below $`53/100`$. This also cautions against using the asymptotic constant as a finite bound.

**31. Reproduction.** In this folder run the strict checker in ../../../../check_verifier_ast.py on verify.py with python3 -OB and --strict, then python3 -OB -S verify.py twice and compare with results.txt. Run `(cd ../.. && sha256sum -c manifest.sha256)`. The finite controls use the shared oracle for lengths, totients and distances. They check actual races, small allocation minima, primitive tests, parity and the rational brackets. The large score examples verify only scaled allocations and actual list counts. The eight-choice checks establish only comparisons among those candidates at their finite N. Steps 14–30 are new proposals awaiting independent review.
