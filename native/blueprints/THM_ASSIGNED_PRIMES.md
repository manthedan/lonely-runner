# A conditional Poisson law from assigned prime powers

[THM_ASSIGNED_PRIMES](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_ASSIGNED_PRIMES].** Let $`V`$ consist of at most $`N`$ distinct positive integers, $`N\to\infty`$. Choose $`G=\prod_i P_i`$ with powers $`P_i`$ of distinct primes $`p_i`$. Assign every label $`v`$ to **one** index $`i`$ with $`P_i\nmid v`$. Write $`V_i`$ for that group, and $`L_i=\{v:P_i\nmid v\}`$. Assume $`\beta=\max_i |L_i|/N\to0,\qquad p_*=\min_i p_i\to\infty.`$ Use $`m(U)`$ for the expected count of distinct centers $`n/v`$ hit by $`v\in U`$ at radius $`1/N`$ for uniform time. Thus $`m(U)`$ charges only the widest interval at each center, using the least speed **in** $`U`$. Put $`\Delta=\sum_i m(V_i)-m(V)\ge0.`$ We allow arbitrary overlap of the $`L_i`$ and arbitrary heights of both $`G`$ and the speeds.

**Step 2 [uses 1]. Theorem.** If $`\Delta\to0`$, the full packets have the Poisson law of their actual intensity, asymptotically conditionally on $`Gt`$. Precisely, fix $`M,d\ge1`$ integral and $`R>0`$, and take $`t`$ uniform modulo $`M`$. Group all letters $`(v,n\bmod M, z),\qquad v\in V,\quad n\in\mathbb Z,\quad z=N(dvt-n)\in[-R,R],`$ by common center $`n/v`$, in increasing speed order. Assign any finite alphabet from the label, its numerator residue and the error, using a uniformly bounded number of error intervals per label and residue. For any fixed finite classification of the nonempty words, let $`\mathbf C`$ count packets by class. Then

```math
\mathbb E\, d_{\mathrm{TV}}\!\left(\mathcal L(\mathbf C\mid Gt\bmod M),
\bigotimes_j{\mathrm{Pois}}(\mathbb E C_j)\right)\to0. \tag{1}
```

Thus any limit on fixed gates as in [Prefix](LEM_ADELIC_PREFIX.md) has a Poisson packet measure, independent of any limiting observations measurable on those quotients. To recover the gates use $`-n/d`$ as finite numerator, changing the sign convention for the error if necessary, and enlarge the fixed period and the finite alphabet. All labels divisible by $`G`$ outside $`V`$ can be observed on the quotient. No independence is claimed among letters in one word.

**Step 3 [uses 1].** There is also a lower bound without the condition on $`\Delta`$. For the ordinary gate $`M=d=R=1`$, define $`B_i`$ to be the hit event of group $`i`$ and $`\Pi_i f(t)=P_i^{-1}\sum_{j\bmod P_i} f(t+Mj/P_i),\qquad H=\sum_i\Pi_i1_{B_i}.`$ For any $`0\le D\le1`$ measurable on $`Gt\bmod1`$ with $`s=\mathbb E D`$,

```math
\mathbb E[D 1_{\{V\ {\mathrm{misses}}\}}]
  \ge \mathbb E[D e^{-H}]-O(\beta+1/p_*)
  \ge s\exp[-(m(V)+\Delta)/s]-O(\beta+1/p_*). \tag{2}
```

Use zero at $`s=0`$. Compare [Digit Avoidance Theorem 2](../../archive/legacy/digit-avoidance/README.md#2-weighted-intervals-and-finite-torus-quotients), which projects raw rows and works also with small primes. The present cost takes the union within each assigned group. For (1) compare [Poisson Rows](../../archive/legacy/poisson-rows/README.md#1-the-law), which allows general gcd tests under denominator hypotheses. We use ordered observations of actual hits and impose no bound on the sum of reciprocal primes.

**Step 4 [uses 1–2, THM_PACKET_PAIRS].** The list is sparse in every translated progression of length $`O(N)`$. If such a progression contained $`cN`$ labels, then for every $`i`$ at least $`(c-\beta)N`$ terms would be multiples of $`P_i`$. Unless the step is divisible by $`P_i`$ there are $`O(N/p_*+1)`$ such terms. Hence every term is divisible by every $`P_i`$, impossible.

Consequently for a count $`C`$ of packets with a prescribed word property,

```math
\mathbb E C(C-1)=(\mathbb EC)^2+o(1). \tag{3}
```

Use [Packet Pairs Steps 1–3](THM_PACKET_PAIRS.md) unconditionally. Indeed one can work on $`N!`$ as all tests have period $`M`$. Include the alphabet rules as compact labels by extracting endpoints for each residue in a fixed finite list. Equality at a moving error endpoint has uniformly negligible neighborhoods by the raw mean. On each bounded word length this gives continuity off null sets. Longer words are negligible in probability by the expected letter count $`2R|V|/N`$, and the squares of the packet counts are uniformly integrable by [Prefix Step 2](LEM_ADELIC_PREFIX.md). Passing through these approximations on each subsequence proves (3).

**Step 5 [uses 1–2]. Shift bound.** Write $`A_v`$ for the raw hit event in Step 2. Fix $`v,w\in L_i`$. Put $`t'=t+Mj/P_i`$ for uniform $`j\bmod P_i`$. Allow a further independent shift $`Mk/P_a`$ for uniform $`k\bmod P_a`$ with $`a\ne i`$, or zero. Then

```math
\mathbb E[1_{A_v}(t)1_{p_i\nmid j}1_{A_w}(t'+Mk/P_a)]\le4R^2/N^2. \tag{4}
```

Take $`p_*>dM`$ and $`2R<N`$. Use time $`dt`$ modulo one. The difference between the two shifted centers is nonzero whenever $`p_i\nmid j`$, as the $`p_i`$-part of the order of the shift is $`P_i`$ and both unshifted center orders have smaller parts. Without the unit restriction the differences modulo one, with both center indices ranging over a full period, are uniform on the mesh of denominator $`L=\mathrm{lcm}(v,w,P_i,P_a)`$, by addition of cyclic subgroups. Omit $`P_a`$ for the zero shift. Unfold the nonzero differences to the line. For the intersection length $`F(u)`$ of the two intervals at distance $`|u|`$ this costs at most $`(vw/L)\sum_{h\ne0}F(h/L)\le vw\int_\mathbb R F(u)\,du=4R^2/N^2`$ by monotonicity. The unit restriction here is an indicator, not a conditional normalization.

**Step 6 [uses 5].** For any group $`V_i`$ write $`X_i`$ for the indicator that some packet **within this group** satisfies a chosen property increasing under insertion of letters, for example containment of a designated subsequence. Write $`X=\sum X_i`$, $`H=\sum\Pi_i X_i`$. For bounded tests $`F`$ of the whole time, let $`\mathcal E F=\sum_i\mathbb E_{t,j}\big[X_i(t)F(i,t,t')\big].`$ The input and output measures have densities $`X(t)`$ and $`H(t')`$ respectively against uniform time, by self-adjointness. Both have mass at most $`2R`$. For a common chosen property, given $`X_i(t)=1`$ and $`p_i\nmid j`$ we have $`X(t')\le X(t)-1+Y,\qquad H(t')\le H(t)+Z`$ where

```math
Y=\sum_{w\in L_i}1_{A_w}(t'),\qquad
Z=\sum_{a\ne i}\sum_{w\in V_a\cap L_i}\Pi_a1_{A_w}(t').
```

Indeed high labels $`w\notin L_i`$ keep every letter and the relations among their centers. An increasing predicate on their subset could not have been false with the other letters present. Group $`i`$ itself has no high label. The $`i`$th term of $`H`$ is invariant and one applies the same argument after every additional shift in each other term. By (4),

```math
\mathcal E1_{p_i\mid j}\le2R/p_*,
  \qquad \mathcal E[1_{p_i\nmid j}(Y+Z)]\le8R^2\beta. \tag{5}
```

**Step 7 [uses 6].** For (2) take the property of being nonempty. For $`s'\ge0`$, $`0\le a\le1`$, write $`L(s',a)=\mathbb E D\exp(-s'X-aH)`$. By (5),

```math
-\partial_{s'}L(s',a)
  \le e^{-s'}\big(-\partial_aL(s',a)+2R/p_*+8R^2(\max(1,s'))\beta\big).
```

Indeed on the input $`X\ge1`$. The two exponential weights after removing one input hit compare by the one-sided Lipschitz bound, with loss at most $`s'Y+aZ`$ before the factor $`e^{-s'}`$ and at most one on nonunit shifts. $`D`$ does not change. Integrate along $`a=e^{-s'}`$ from zero to infinity, then apply Jensen with $`\mathbb EH\le\sum m(V_i)`$, giving (2).

**Step 8 [uses 1–2].** Now suppose $`\Delta\to0`$. Let $`r(c)`$ be the number of groups supplying letters to an occupied center $`c`$ on this gate. Then $`\mathbb E\sum_c(r(c)-1)=R\Delta.`$ This is linear in the radius by summing the widest length in each group and subtracting the widest overall. Furthermore the expected total number of ordered pairs of distinct centers within the individual groups is $`O_R(\beta)`$ by the same nonzero-difference argument as in Step 5 without shifts. Let $`C`$ count the global packets satisfying the chosen property. Hence $`\mathbb E|X-C|=o(1)`$: deleting comparisons across groups costs at most $`r(c)+1\le3(r(c)-1)`$ on shared centers, then reducing several successes in a group to one costs at most its ordered pair count.

**Step 9 [uses 4,6,8]. Concentration.** Put $`m=\mathbb EC`$. For fixed $`K\ge1`$ the same one-sided comparison with truncations gives

```math
\begin{aligned}
  \mathbb E H(H\wedge K)&\le \mathbb E X(H\wedge K)+o_K(1),\\
  \mathbb E H(X\wedge K)&\le \mathbb E X((X-1)_+\wedge K)+o_K(1)
    \le m^2+o_K(1).
\end{aligned}
```

For the last inequality replace $`X`$ by $`C`$ using the $`2K`$-Lipschitz bound, then apply (3). In the first line replace $`X`$ by $`C`$ too. Cauchy now gives $`\limsup\mathbb E H(H\wedge K)=O_R(1)`$ uniformly in fixed $`K`$, proving uniform integrability of $`H`$.

In any joint limit $`(X',H')`$ along which $`m\to m'`$ both means equal $`m'`$ by uniform integrability. Pass through the two inequalities at fixed $`K`$ and increase $`K`$. This gives $`\mathbb E(H')^2\le\mathbb EX'H'\le(m')^2.`$ Thus $`\mathbb E|H-m|\to0`$.

**Step 10 [uses 9]. Words.** For every fixed nonempty word $`a`$, let $`X_{i,a}`$ indicate that group $`i`$ has exactly one packet, with word $`a`$. Then $`\sum_i \Pi_i X_{i,a}=\mathbb E C_a+o_{L^1}(1),`$ where $`C_a`$ counts global packets with that word. Use the difference of the two increasing properties “some packet contains $`a`$ as a subsequence” and “some packet of length $`>|a|`$ contains $`a`$ as a subsequence”. These agree with the required difference test on groups with at most one packet. The total expected discrepancy is $`O_R(\beta)`$ by Step 8, and taking the projections does not increase the $`L^1`$ error. The difference of the two global counts gives $`C_a`$ exactly.

**Step 11 [uses 5,8,10].** Form the vector $`\mathbf X`$ with coordinates $`\sum_i X_{i,a}`$ on a fixed finite list of words. It agrees with the global count vector in probability. For any $`|f|\le1`$ on count vectors, $`|D|\le1`$ measurable on $`Gt\bmod M`$, and coordinate $`a`$ with unit vector $`e_a`$,

```math
\mathbb E D X_a f(\mathbf X-e_a)
  =(\mathbb E C_a)\mathbb E D f(\mathbf X)+o(1). \tag{6}
```

Use the shift of Step 6 with input $`X_{i,a}`$. Except on mass $`o(1)`$ the vector at the output is exactly $`\mathbf X-e_a`$. Indeed (5) excludes any output low hit and the nonunit shifts. Other groups have no input low hits except on negligible mass: at centers different from the input packet this costs at most $`4R^2\beta`$ by summing the ordinary distinct-center bound on $`v\in V_i,w\in L_i`$, and at shared centers the total is at most $`\mathbb E\sum_{r(c)\ge2}r(c)\le2R\Delta`$. All remaining letters are high and unchanged. The output density is the one in Step 10. This proves (6) uniformly.

**Step 12 [uses 11].** Take $`f`$ to be each point indicator and allow arbitrary $`D`$ as in (6). Writing $`P(u)=\Pr(\mathbf X=u\mid Gt\bmod M)`$, we obtain $`(u_a+1)P(u+e_a)-(\mathbb E C_a)P(u)=o_{L^1}(1).`$ Recursion gives the product Poisson probabilities up to the common normalizing factor at zero. That factor converges to the required one in mean difference, by summing first on a fixed bounded box and increasing it, since both expected tails are bounded by $`2R`$ divided by the side length. This proves (1) for finitely many words. Omitting all words longer than $`J`$ costs at most $`2R/J`$ in both the actual law and the Poisson intensities. Group the remaining coordinates into classes and send $`J`$ to infinity to finish. Finite regular partitions and the raw letter bound yield the stated limiting consequence.
