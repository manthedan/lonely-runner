# How large can a necessary prime be at a bounded exceptional budget?

An extra stress test of J1, K1 and V8. This is a proposed extension for independent review. Its inputs are U2–9, J2–10 and the congruence construction of K7 as checked in [the review](blueprint.md). It uses no quadratic isolation and no stationarity claim about K. All optimum comparisons are for strict length with the positions free.

**P1. Claim.** Use either prime class of J, $`k\to\infty,\ k\le m=o(k\sqrt R),\ R=\log(N/k)\to\infty`$, and fix $`H\ge0`$. Suppose $`\limsup H_*/k\le H`$. There is an absolute A such that **every** prescribed step in the class divisible by all allowed primes through $`A e^H/(1+H)`$ asymptotically attains the free optimum at the same N, even with primitivity required. More precisely the infima of $`p_N/B`$ differ by $`o(1)`$, also a relative estimate by (L).
Conversely, for a small absolute $`c>0`$, **each** allowed prime $`7\le p\le c e^H/(1+H)`$ is necessary on some sequence with $`m=k,\ H_*/k\to H`$. Excluding that p alone raises the normalized optimum by a positive amount depending on p. Thus the smallest uniform cutoff has order $`e^H/(1+H)`$ as H grows, taking the large-N limit first. For sufficiently small H the exact J list suffices and is necessary (P10).

**P2. Finite reduction.** Let $`x=d/k,\ Y_q=\beta(q),\ q=N-d`$. Minimize

```math
M_N=\min \frac2k\sum_{d\in I} c_d,\qquad c_d=xY_q A_{n_d}(q),
  \quad I\subset[1,N-1],\quad |I|=\sum_I n_d=k,\quad n_d\in\mathbb Z_{\ge0}.
```

Use J3 with the full allowed class, or a given nonempty support, extending the product constantly past its last eligible prime and using 1 if there are none. For the latter, steps use primes only from that support. Any finite assignment uses finitely many primes. The optimum normalized length is $`M_N+o(1)`$. Indeed for the lower bound take (1) of J on any bounded-cost sequence, adding missing sites on free $`d\le2k`$ and padding rows. By (L) this costs $`O_H(1/\log T)`$ at fixed truncation T. For the converse, in every minimizing assignment $`c_d\le1`$, since for $`d>k`$ one can substitute a free site at $`d'\le k`$. With $`Z=\sum_I\log_+x`$, U8 at $`\eta=1/4`$, $`A_n\ge1/(n+1)`$, $`\sum\log(n_d+1)\le k\log2`$ and $`\sum\log_- x\le k`$ give

```math
0\ge\sum_I\log c_d\ge 3Z/4-(H+O(1))k. \tag{P}
```

Here $`\log_- x=\max(0,-\log x)`$. Replace the $`O_H(k/\log T)`$ sites past Tk as above with no rows. If necessary free a row for 1 by deleting a last assignment at a remaining site, increasing its cost by at most one. Realize the retained prime tests, fill outsiders, and pair $`m-k`$ additional holes as in J10. The J4 upper bound and U2 give the claim by letting T grow. This works also for a prescribed step $`Q>1`$ with the specified support.

**P3. A lower bound for the best next saving.** For a minimizing assignment in the full class put $`\lambda=\max_I c_d/p_{n_d+1}(q)`$. Then $`\liminf\lambda\ge c_1e^{-H}`$ with $`c_1>0`$ absolute. To see this, for a cutoff D set

```math
G_D(q)=\max\big(\{1\}\cup\{p_i(q)2^{-i}:p_i(q)\le D\}\big).
```

In the independent law of J5, $`\sup_D\mathbb EG_D^2<\infty`$. For the ith allowed prime $`l_i`$ the number of eligible primes through it has each independent success probability at least one half. Thus writing that count as $`J_i`$, $`\mathbb E4^{-J_i}`$ is at most $`(5/8)^i`$. Sum $`l_i^2(5/8)^i`$ using $`l_i\ll i\log(2i)`$.

**P4 [P2–3].** Restrict to $`I'=\{d\in I:x\le T,\ p_{n_d+1}\le D\}`$. There

```math
\log p_{n_d+1}\le(n_d+1)\log2+\tfrac12\log_+ x+\log_+(G_D/\sqrt{x}).
```

The last sum over **all** $`d\le Tk`$, divided by k, has limsup bounded by $`\mathbb E\int_0^\infty\log_+(G_D/\sqrt{x})dx=\mathbb EG_D^2/2`$ by periodic counting and the integrable small-x log at fixed D. Since $`c_d\le1`$, (P) gives $`|I'|\log\lambda\ge-(H+O(1)+o_{D,T}(1))k`$, with absolute bounded term. The retained proportion can be made arbitrarily close to one. First fix T large by (P), then discard $`n_d>J`$ at cost $`\le k/J`$, then choose D large at fixed T,J by the finite prime law, as the chance of at most J eligible primes through D tends to zero. Let the discarded fraction tend to zero at fixed H. This proves P3.

**P5. Row exchange.** At every site with at least one assigned row the last saving $`c_d/(p_{n_d}-1)`$ is at least $`\lambda`$, by moving a row to a best alternative, or by decreasing savings if it is the same site. In particular $`p_{n_d}=O(e^H)`$ and $`xY_q\le n_d+1=O(e^H)`$ eventually. Let $`P=A e^H/(1+H)`$, $`J=\lfloor\sqrt P\rfloor`$. If more than J sites use primes above P, choose one such d and remove the last row at J others, for cost at most $`J/(P-1)`$. Replace d by a free $`d'\le2k`$ with J rows, padding any surplus. Its cost is $`\ll1/\log J`$, since each of the first J allowed primes occurs either in $`Y_{q'}`$ or in $`A_J(q')`$. Thus optimality forces

```math
\lambda(P-1)\le c_d\ll1/\log P.
```

This contradicts P3 for large enough absolute A, since $`P\log P\gg A e^H`$. Delete all assignments at the at most J offending sites instead, at normalized cost $`O_H(1/k)`$, and use P2. This proves sufficiency.

**P6. Forcing a prescribed prime.** Fix a prime $`p\ge7`$, set $`b=\prod_{\ell\le p}(1-1/\ell)`$ over **all** primes, $`t=b/256,\ u=t/(2p)`$. Assume $`H\ge\log(10/u)`$, as follows in P1 for sufficiently small c by $`b\gg1/\log p`$. Use the **untilted** law on $`x>0`$ and divisibilities with measure $`dx\,d\Pr`$. Write $`w=xY`$. We prescribe log reductions $`z\ge0`$ and minimize pointwise between discarding a site for price t or selecting at price $`w e^{-z} A_n+un`$. With no reduction, every $`w>1/16`$ is discarded. Indeed for $`n\le2p`$, $`A_n\ge b(1-1/(p+1))^{2p}\ge b e^{-2}`$, and larger n cost more than t in rows alone. The set $`U=\{w\le1/16\}`$ has mass $`C/16<3/16`$, since $`C\le e`$.

**P7. Three types of selected sites [P6].**
1. Take $`1\le x\le2`$, all primes below p dividing, p absent, $`w\ge b/2`$. The mass f satisfies $`0<f\le1/30`$, since the conditional expected reciprocal product above p is at most $`e^{1/p}<2`$. Put $`w e^{-z}=(p+1)u`$. First eligible p saves $`(p+1)u/p`$, second saves strictly less than u, so one row wins. Excluding p raises the minimum price by exactly $`u/p`$, including the discard option.
2. Take mass $`(1-f)/2`$ in $`1\le x\le10`$ with none of 2,3,5 dividing and $`w\ge1/4`$. There is room since the conditional expected reciprocal product is at most $`e^{1/5}`$, so this region has mass at least $`9(4/15)(1-e^{1/5}/4)>1`$. Put $`w e^{-z}=9u`$. Exactly two rows win, 2 and 3 or 3 and 5, by comparing successive savings with u. Their price is at most $`11u<t`$.
3. Take the remaining mass $`(1-f)/2`$, including the rest of U and filling from unused $`1\le x\le10`$. Set $`w e^{-z}=\min(w,u)`$, so zero rows win. Choose partial regions by x cutoffs, possible by continuity. Every other site has $`z=0`$ and is discarded. All boundaries are null conditional on prime data. In total the site and row masses both equal one and $`\int z\le\log(10/u)\le H`$.

**P8. Transfer [P6–7].** Use K7 with $`m=k,\ \log\log Y_0=Hk`$, prescribing zero residues through $`k^2`$. On $`d\le Tk`$ use the three regions with $`Y'_q`$ and the actual finite prime data. Their normalized counts, costs and log sums converge on each compact by K3. Tails vanish in the iterated limit by finite mass and bounded selected weights, counts and charges. Adjust sites and rows as in J10 and give each selected depth extra primes above $`k^2`$ to its assigned z, with surplus primes given zero residue. The total shortage is $`o(k)`$, the excess $`O(1/k)`$. Use a slow diagonal $`Tk<k^2`$. On every fixed compact the actual extra log factors differ from the prescribed profile by $`o(k)`$ in summed absolute value. Indeed allocated primes cannot repeat within this range, primes from k to $`k^2`$ cost $`o_T(k)`$, and primes past $`Y_0`$ cost $`o(1)`$ each site. Changes on $`o(k)`$ sites with bounded prescribed z are harmless. The chosen assignments give the desired upper bound by J4 and J10, using step $`6p`$ or $`15p`$, including speed 1 after releasing a row.

**P9. Necessity [P2,P8].** Put $`D=(t-\min_n(w e^{-z}A_n+un))_+`$. On competing assignments $`w e^{-z} A_n\ge t-un-D`$. At integer sites use actual $`xY_q`$ in place of $`w e^{-z}`$. For the lower bound discard sites past Tk by (P), extend the nonnegative D sum to all sites through Tk and use compact convergence from P8. D needs only primes with $`\ell\le2p`$, because at a profitable site the saving of the last row is $`w e^{-z} A_n/(p_n-1)\ge u`$ and $`w e^{-z} A_n\le t-n\,u`$. D is Lipschitz in its weight. Letting T grow gives $`2(t-u-\int D)`$ as a lower bound, attained by P7–8. Excluding p decreases $`\int D`$ by at least $`fu/p`$, proving necessity. The order assertion uses that some prime lies between $`aX`$ and X for large X and some absolute $`a>0`$, by the elementary prime bounds.

**P10. Small positive budgets.** Along any sequence $`H_*/k\to0`$, full-class minimizing assignments in P2 have vanishing average slack in J6 at the J8 prices. Precisely, on any fixed compact sum the nonnegative slack $`xY_q A_n/a+\nu n-1+D`$ on selected sites and D on discarded sites, dividing by k. Its limsup is zero by (P), J5–9 and $`M_N\to K`$, applying the bound on a larger compact and then letting its endpoint tend to infinity.
For any small $`\delta>0`$, positive mass on some compact has no eligible primes through 7 and $`1+\delta/2<w=xY/a<1+\delta`$. Choosing zero rows there wastes at least $`\delta/2`$ in credit. Choosing any positive count costs at least $`(1+\delta/2)(1-1/11)+\nu>1`$ for small $`\delta`$, since the first marginal saving is below $`\nu`$ and later savings decrease. Thus a discarded site exists there, forcing all $`c_d\le a(1+\delta)`$ by exchange. Another positive mass has the first allowed prime $`p_1`$ eligible and $`\nu-\delta<w/p_1<\nu-\delta/2`$, where selection with zero rows is uniformly strict. Thus $`\lambda\ge a(\nu-\delta)`$. Since $`10\nu>1`$, P5 excludes every prime at least 11 for sufficiently small $`\delta`$.
An absolute neighborhood $`\limsup H_*/k\le H_0`$ with $`H_0>0`$ inherits this exclusion, else choosing one arbitrarily large violating index from a sequence for each $`H_0=1/j`$, with $`k,R\ge j`$ and $`m/(k\sqrt R)\le1/j`$, contradicts the zero-limit result. The same diagonal using the strict J9 gaps keeps at least half of each gap upon omission, shrinking $`H_0`$ as needed. This establishes the last claim of P1.
