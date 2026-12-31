# The price of a whole window at fixed prime rank

Proposed synthesis of [W](blueprint.md), [C](copies.md) and [S](survival.md). A window of width $`1/(8N)`$ already shows two different changes of scale. Losing a nonvanishing fraction *after* the common divisibility tests is easier than improving by an unbounded factor on the worst aligned example.

## F. Worst survival

**F1.** Use W1 and $`0<s\le1/N`$. Put $`A(m)=\prod_{i=1}^m(1-1/p_i)`$ for the first m primes, including 2. Use $`A(0)=1`$. Write $`\bar p=s^{-1}\int_I p(x)\,dx`$. Under W3's unrestricted budget, $`\bar p\ge(1-o(1))A(m)`$. Indeed avoid one prime from each small order as in W4. This argument works even above an arbitrary measurable subset of I having fixed positive relative length, taking the average there.

Now let each b have at most r distinct primes, r fixed. Put

```math
L=\log\log M,\quad T_0=M\sqrt{\log M/L^{r-1}},\qquad Z=(m/T_0)^{2/3}.
```

Assume $`m\le M^{1+c}`$ with fixed $`0<c<1/(2r-1)`$. We claim the following two bounds:

```math
\bar p\ge A(m)\exp(-O_r(1+Z)),\qquad
\bar p\ge(1-o(1))A(m)\quad\text{if } Z=o(L).
```

In the first bound, restricting to any fixed positive relative length is allowed with the implicit constant also depending on that relative length. In the second bound only the error term changes.

**F2. Sharpness for actual races.** At $`s=1/(8N)`$ the second bound is attained to relative error $`o(1)`$. If $`Z/L\to\infty`$ there are full primitive lists with $`\bar p\le \exp(-\Omega_r(Z))=o(A(m))`$, and in fact this bound holds at every x of their window. For the examples it suffices to run along $`N=J^2`$, J divisible by four. Thus the worst negative log of survival is of order

```math
\log\log(3+m)+Z\qquad(m\ge1)
```

along those N. We do not identify the constant at $`Z\asymp L`$. W3 and S1 concern different quantities, respectively *loss conditional on a common restriction* and *existence*. All counterexamples here have successful lifts.

## F. Proof of the lower estimates

**F3. Accounting for the nonuniform law.** Use S2–5 and S8–11 with $`T=M^{1+c'}`$ for the larger permitted exponent. All choices are in the finite fiber over x. The initial law $`\nu`$ passes $`b<B`$ among handled rows with probability one, at uniform cost factor at least $`A(m)`$. Call the event of those initial prime restrictions E. On every path that $`\mu_x`$ samples, the likelihood ratio of uniform to $`\mu_x`$ is precisely

```math
\Pr_{\mathrm{unif}}(E)\prod_{p>y:\ R_p\le 1/\log T}(1-R_p).
```

This is the product rule for each chosen digit, valid on the support even when some other paths have zero sampling mass. Let $`U=\sum_{p>y} R_p`$, so this ratio is at least $`\Pr_{\mathrm{unif}}(E)e^{-2U}`$. The combined probability of *actual* failure under $`\mu_x`$ and uniform x is $`o(1)`$ by S.

**F4. Total expected charge.** At fixed x the expected contribution of any one handled congruence to the sum of risks is bounded by $`O_r(1/b)`$ using (4) on its earlier coordinates and the single terminal factor in S7. The retained orders $`b\ge B`$ may also include rows with $`H<M/8`$ since S2 uses a different cutoff from W. Keep E exactly as in S2.

For the part with $`B\le H<M/8`$, all contacts throughout I have a single direction by W2. For a given b they forbid a single class, so even at a fixed x charge at most $`O_r(1/b)`$ once. Summing over $`B\le b\le M`$, $`\omega(b)\le r`$, gives $`O_r((1+L)^r)`$, which alone would be too large at the transition. We choose T based on m to remove this loss in the next step.

**F5.** For $`m\le M(\log M)^{2+r}`$ take $`T=M(\log M)^{5+r}`$, replacing the larger T in F3. The S proof still works: choose any fixed permitted $`c'>0`$ as an upper bound on the exponent and use $`m\log^2 T=o(T)`$. Now $`B=M/(8(\log M)^{5+r})`$, so E2 summed over $`O_r(1+L)`$ dyadic bands bounds F4's low contribution by $`O_r((1+L)^r/\log M)=o(1)`$. For larger m keep T from F3. Then $`Z\gg_r(1+L)^r`$, so F4 is sufficient.

For $`M/8\le H\le T`$ use bands $`D\le H<2D`$ beginning at $`M/8`$. On each band G2 and E2 give a total expected charge integrated in x of at most

```math
O_r\big(\min\{(D/T_0)^2,m/D\}\big).
```

Indeed count each direction and b once on the longest interval, paying $`O_r(1/D)`$. Here $`\log D\asymp\log M`$. The dyadic sum is $`O_r(Z)`$, splitting at $`D=(mT_0^2)^{1/3}`$ and taking zero if m is zero. Hence $`\mathbb E U\ll_r 1+Z`$. Keep paths with $`U\le C(1+Z)`$ by Markov, and remove all failures. By taking C large this leaves at least half the mass even on the specified positive portion of I. F3 proves the first bound.

**F6. Two kinds of x.** For the second bound W4 already handles $`m\le M`$. Otherwise $`Z=o(L)`$ and $`M<m\le M(\log M)^{2+r}`$; take the smaller T from F5. A short direction at x means some primitive pair $`a\ge1,j`$ with $`Nsa\le B`$ and $`N|ax-j|\le B`$. Every handled contact at this x must agree with it since the cross determinant is bounded by $`2BT/M^2<1`$. At such x choose the initial prime restrictions for *all* handled rows, and make no later changes. They pass simultaneously with uniform probability at least $`A(m)`$. S5 still controls the omitted rows on average under this law.

Outside those x we can discard normalized length $`o(1)`$ to arrange that **every** handled contact has $`b\ge\sqrt M`$. Otherwise reduce a contact with smaller b to $`j'/a'`$. We must have $`Nsa'>B`$, since $`N|a'x-j'|\le\sqrt M<B`$. Its possible x occupy normalized length at most $`2\sqrt M/B`$. The number of primitive directions anywhere for these contacts is $`O((T/M)^2)`$ by angular separation as in G2 in one box of size T. Their product tends to zero.

**F7.** On these remaining x modify only E in F3. For each handled $`b<B`$ with contact choose one prime power divisor $`p^e\ge M^{1/(2r)}`$. For a given prime keep only the smallest chosen exponent. The forbidden classes at that prime are nested by S2. The cost $`\Pr_{\mathrm{unif}}(E)`$ is now bounded below by a positive constant depending only on r. Indeed the reciprocal sum for $`p\le M^{1/(2r)}`$ is at most one, and for larger primes up to T use E2. At most one residue class of some power is removed on each full prime coordinate. This keeps (4) and every subsequent upper bound, including F4–5, unchanged. Outside normalized x length $`o(1)`$, at least half the sampled paths pass everything with $`U\le\sqrt{(1+Z)L}=o(L)`$, by F5 and Markov. Their uniform survival is at least $`\exp(-o(L))`$, larger than $`A(m)\ll1/\log M`$. On the short-direction part of F6 the normalized integrated error relative to $`A(m)`$ caused by the tail is $`o(1)`$ since it is bounded by failure under the fixed restrictions. This proves the second bound, also on every subset of fixed positive relative length.

## F. Constructions for the upper estimates

**F8. Alignment.** For $`s=1/(8N)`$, take $`I=[1/(16N),3/(16N)]`$, Q the product of the first m primes and the m extras $`Q/p_i`$. For $`m\le M^{1+c}`$ with $`c<1`$, all these primes are $`o(N)`$ by E2. Thus each hit is exactly $`p_i\mid k`$ throughout I. Take W the first $`N-1-m`$ consecutive integers starting at 17. They clear throughout I, since the smallest product exceeds $`1/N`$ and the largest is bounded away from one. This gives survival exactly $`A(m)`$. For $`m=0`$ set $`Q=1`$.

**F9. Many directions.** Let $`Z/L\to\infty`$. In C7–8 take $`R=\lfloor c_r \sqrt Z R_0\rfloor`$ for a sufficiently small constant $`c_r>0`$, where $`R_0=\sqrt{\log J/(\log\log J)^{r-1}}`$. This makes the count at most m and gives the required upper bound when $`R\le\exp(\sqrt{\log J})`$, on replacing the lower small-prime cutoff there by $`\max\{(\log J)^{10},R^3\}`$. The prime reciprocal mass between this cutoff and $`X^{1/(2r)}`$ is still $`\gg_r\log\log J`$. Discarding primes dividing any a costs $`o(1)`$ in reciprocal mass there since at most $`O(R^2\log J)`$ primes are excluded. In general $`R\le J^{1/3}`$ eventually as $`m\le M^{1+c}`$ with c fixed below 1.

**F10. Reuse the small primes.** If $`R>\exp(\sqrt{\log J})`$, take each squarefree d with $`r-1`$ prime factors and $`d\le R^{1/4}`$ (only 1 for $`r=1`$). The sum of $`1/d`$ is $`\asymp_r(\log\log J)^{r-1}`$, by restricting every prime to $`R^{1/(4r)}`$ for the lower estimate. Take $`b=dp`$ with p prime in $`[X/d,2X/d]`$, omitting primes dividing any a. There remain $`\gg X/(d\log J)`$ choices since $`R^2\log J=o(X/(d\log J))`$. They exceed $`2R^2`$. Include the direction only when $`(a,d)=1`$. Fractions remain distinct, the order is b, and as in C7 the total number of extras is $`O_r(JR^3/R_0^2)`$ where the constant is independent of the chosen $`c_r`$.

**F11.** Condition on k modulo all small primes used for d, extending Q by independent unused coordinates for counting if necessary. For fixed d, the condition for activation at the small coordinates is

```math
(Jk+1)A+kB=0\bmod d.
```

There are $`\varphi(d)`$ classes of pairs mod d satisfying this condition with no prime of d dividing both entries. At each prime the equation is nonzero linear, giving $`p'-1`$ choices of a nonzero vector. Each such class gives $`\gg (R/d)^2`$ coprime pairs in $`[1,R]^2`$. Indeed subtract at most $`\sum_{\ell\le R,\ \ell\ {\mathrm{prime}},\ \ell\nmid d}(R/(d\ell)+1)^2`$, with main coefficient at most $`\sum_{n\ge2}1/n^2<1`$ and errors $`O((R/d)\log R+R)=o((R/d)^2)`$. These pairs automatically satisfy $`(a,d)=1`$: otherwise a common prime divides A and then B. Hence at least $`c(r)R^2/d`$ directions are active, uniformly for all choices of k.

**F12.** For fixed large p let $`\mathcal D_p`$ be its candidate d's, all lying in $`[X/p,2X/p]`$. If two of them are active at one direction, that direction solves the equation mod their least common multiple l, so there are at most $`l(R/l+1)^2\ll R^2/l`$ such directions since $`l\le R^{1/2}`$. As in C8,

```math
\sum_{d,d'\in\mathcal D_p}1/[d,d']\ll_r \sum_{d\in\mathcal D_p}1/d.
```

By Cauchy and F11, at least $`c(r)R^2\sum_{d\in\mathcal D_p}1/d`$ distinct directions forbid a residue at p. These residues are different by C3, and the large primes act independently given the small coordinates. The negative log of conditional survival is thus at least

```math
c(r)R^2\sum_d \frac1d\sum_{p\text{ for }d}\frac1p
  \gg_r R^2/R_0^2\gg_r Z.
```

The estimate is uniform in the conditioned digits.

**F13.** In either construction pad to exactly m outsiders using one new denominator per unused prime larger than $`N^2`$, numerator one. Take Q to be the lcm of all actual orders and use C6 for W. All earlier fractions are unaffected and padding cannot increase survival. Closed or strict existence in these examples can still be seen by setting $`k=0`$ on the original prime coordinates and choosing a passing residue on every padding prime, possible uniformly for the whole interval. Thus these are primitive ordinary races, with positive strict times. This concludes F2. A change from W3 to F1 changes the price being optimized. The former counts overlap *beyond* the common obstruction, the latter minimizes the entire surviving fraction.
