# A gap or two consecutive counts off any proper initial grid

<!-- Sprint 10 (29 December 2026) source file chair/ends/windows.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

Chair draft for hostile review, 29 December 2026. The two inputs are the retained change estimate in [Terminal overlap §1](terminal.md) and the enlarged-count variance in [§3](terminal.md). The long-window arithmetic adapts Singleton §§8–12. Neither a prior safe point nor the polynomial comparison is needed.

## 1. Claim and sharp boundary

Fix $`0<C<1`$ and $`A_0<\infty`$. Let $`g`$ be any positive integer varying with $`N`$, let $`G`$ be **any** subset of $`g[1,CN]`$ up to $`o(N)`$ other speeds, and $`R`$ **any** set of $`\le A_0 N`$ distinct positive integers. For $`F`$ the times clearing $`G`$ strictly at $`1/N`$, let $`X`$ count distinct rational centers hit by $`R`$ at radius $`1/N`$ in phase, electing the widest interval at a shared center. For any varying set $`\mathcal J_N`$ of **positive** integers containing no consecutive pair,

```math
\liminf_{N\to\infty}\Pr(F,\ X\notin\mathcal J_N)>0. \tag{W}
```

In particular take $`\mathcal J_N=\{1\}`$. If the conditional mean has upper limit at most one then strict safe length has positive lower limit, by $`\int_F X=\Pr(F)-\Pr(F,X=0)+\int_F(X-1)_+`$. If instead the full union of bad intervals nearly covers the circle, both parities have positive lower probability on $`F`$. In fact two consecutive positive counts have masses bounded below there, allowing the pair to depend on $`N`$. Otherwise extract converging masses at each count and use the support of the limit as the forbidden set. The bound $`\int X\le2A_0`$ controls tails.

The boundary $`C=1`$ fails **even with a positive length condition**. Take the ordinary ladder, $`G=(N/2,N)\cap\mathbb Z`$ and $`R=[1,\lfloor N/2\rfloor]`$. Every time is hit up to a null set. Distinct centers from $`R`$ have disjoint interiors by spacing. Thus $`X=1`$ on $`F`$ almost everywhere. Yet $`\liminf\Pr(F)\ge1/18`$. The raw mean for $`G`$ tends to one, and for each integer $`N/4<j<N/3`$ the label $`3j`$ loses at least a third of its centers to $`2j`$, saving $`2/(3N)`$ in mean. Moving the top $`o(N)`$ labels to $`R`$ costs only $`o(1)`$ in the assertion, so a varying cutoff tending to one cannot be substituted.

## 2. The fast part must change locally [uses 1, Terminal overlap §§1,3]

Delete the $`o(N)`$ other core speeds at cost $`o(1)`$, and enlarge $`G`$ to $`g[1,\lfloor CN\rfloor]`$, shrinking its survivor event to $`U`$. Suppose $`e_N=\Pr(U,X\notin\mathcal J_N)\to0`$. Use the election in $`R`$ alone. Put $`x_v=v/(gN)`$, $`v/g=A/B`$ reduced. For $`c>0`$ let $`U_c`$ consist of times in $`U`$ at distance at least $`c/(gN^2)`$ from $`U^c`$. Fix a small $`c`$ with $`\liminf|U_{2c}|>0`$. Such a $`c`$ follows from the construction in the first two paragraphs of §4 at any one fixed small $`\delta`$, independently of this proof.

Write $`m(y)`$ for the sum of lengths of winner intervals at $`x_v\ge y`$, and $`m_*(y)`$ for the same sum restricted to intervals wholly inside $`U_c`$. Uniformly for $`y\ge1`$,

```math
m_*(y)\ \ge c_1 m(y)-O(1/y+1/N) \tag{1}
```

with $`c_1>0`$. For $`y\ge4/c`$ enlarge all those intervals by $`L=\min(cy/4,N/2)`$ and weight them by $`1/L`$. An enlarged interval meeting $`U_{2c}`$ has its original inside $`U_c`$, by $`(L+1)/(N v)\le c/(gN^2)`$. Thus $`m_*(y)`$ dominates the integral of this density over $`U_{2c}`$. By [the variance estimate](terminal.md) and Chebyshev that integral is $`\gg m(y)`$ if $`Lm(y)`$ exceeds a sufficiently large constant. Otherwise $`m(y)\ll1/y+1/N`$. Smaller $`y`$ cost a constant.

For $`h=a/(gN^2)`$, $`0<a<\min(c/2,1/2)`$, the change sum is $`s(a)=\frac a2\int_0^{2/a}m(y)\,dy`$. The same expression with $`m_*`$ counts the total length of terminal strips of duration $`\min(h,\text{interval length})`$ inside the selected intervals. By (1) this is at least $`c_1s(a)-O(a\log(2/a)+N^{-1})`$.

## 3. No interior endpoints at bounded scale [uses 2]

For $`u`$ uniform in $`[h,2h]`$, each of those terminal occurrences is a departure, and both times belong to $`U`$. If exactly one real interval changes, the two counts differ by one, impossible if they are both in $`\mathcal J_N`$. All other marked departures are charged to $`K'(K'-1)`$ for the number $`K'`$ of changes. Thus by THM_RETAINED_SIZE, used on the full election in $`R`$,

```math
c_1 s(a)\le 2e_N+O(a\log(2/a)+N^{-1}+s(a)(s(a)^\gamma+N^{-\gamma})).
```

All constants are independent of $`a`$. This forces $`\limsup_N s(a)\ll a\log(2/a)`$ for every sufficiently small fixed $`a`$. Indeed absorb the nonlinear term up to a small fixed threshold for $`s(a)`$. For small enough $`a_0`$ and all large $`N`$, continuity from $`s(0)=0`$ forbids a first crossing of the threshold on $`[0,a_0]`$. In particular $`\limsup_N m(M)\to0`$ as $`M\to\infty`$, by $`m(M)\le s(2/M)`$.

For any fixed $`M,\tau>0`$, the number per period of endpoints in $`U_\tau`$ of winning intervals with $`x_v\le M`$ is $`o(gN^2)`$. Take $`a<\min(\tau/4,1/(2M))`$. In the length $`h`$ before each right endpoint there is a departure with both times in $`U`$. Counting with multiplicity, $`h`$ times the number is bounded by $`2e_N+O(s(a)(s(a)^\gamma+N^{-\gamma}))`$ as above. Take the upper limit in $`N`$, divide by $`a`$, and send $`a`$ to zero. Reflect for left endpoints.

## 4. Windows inside the grid survivor set

Choose $`1<z_0<z_1<1/C`$, write $`w=z_1-z_0`$, and take $`\delta=2^{-J}`$ sufficiently small depending on these constants. Fix $`\delta`$ before sending $`N`$ to infinity. Put $`P=\delta^{-3}`$, let $`P_g`$ be the product of the primes $`\le P`$ dividing $`g`$, and let $`\beta(q)=\varphi(q)/q`$. Sample

```math
\delta N\le q\le2\delta N\quad\text{with weights }\beta(q),\qquad
b\bmod gq\quad\text{uniform subject to }(b,qP_g)=1,
  \quad z\text{ uniform on }\pm[z_0,z_1],\quad t=\frac{b+z/N}{gq}.
```

Use both signs with equal weight. Put $`D_q=\prod_{p\mid P_g,\ p\nmid q}p`$. The number of eligible $`b`$'s is $`gq\beta(q)\beta(D_q)`$, and $`Z=\sum_q\beta(q)\sim\delta N/\zeta(2)`$ by Möbius inversion.

Each signed interval is in some $`U_\tau`$, with $`\tau>0`$ independent of $`N`$. At core index $`i`$ not divisible by $`q`$, the phase distance is at least $`(1-Cz_1)/q`$, and at a multiple it is at least $`z_0/N`$ for large $`N`$, since $`i/q\le C/\delta`$. These inequalities leave a fixed margin in units $`1/N`$. The intervals are disjoint for small $`\delta`$ by reduced spacing in $`gt`$ or separation of lifts of the same fraction. The density is $`N/(2wZ\beta(D_q))=O_\delta(1)`$, and each interval has probability $`O_\delta(1/(gN^2))`$.

By §3 a sampled interval contains no endpoint of a winner with $`x_v\le M`$ except with probability $`o(1)`$. At fixed $`\delta`$, the probability that a sampled time meets a faster interval is bounded by $`O_\delta(m(M))`$. Take $`N\to\infty`$ then $`M\to\infty`$. Thus with probability $`1-o(1)`$ the count is in $`\mathcal J_N`$ and **every** winner active at the sampled time spans its whole signed window. Each such winner satisfies

```math
v/g\le 2q/w,\qquad x_v\le K\delta,\quad K=4/w. \tag{2}
```

## 5. Extremely slow labels [uses 2,4]

Pass to subsequences on which the raw fractions $`\#\{v\in R:x_v\le2^{-i}\}/N`$ and the fractions in each fixed dyadic $`B`$-band converge. By a slow diagonal choice $`\kappa_N\downarrow0`$ capture the atom at zero, so

```math
\lim_{\delta\downarrow0}\limsup_N\frac1N
\#\{v\in R:\kappa_N<x_v\le K\delta\}=0. \tag{3}
```

Let $`H`$ be the event that the number of winners with $`x_v\le\kappa_N`$ lies in $`\mathcal J_N`$, leaving the original $`R`$ masks frozen. The boundary of $`H`$ has $`o(gN^2)`$ points. Under uniform time

```math
\limsup_N |H|<1.
```

Indeed, if the count belonged to the allowed set with probability tending to one on a subsequence, its mean would be at least $`1-o(1)`$. Apply THM_RETAINED_SIZE, quoted in [Terminal overlap §1](terminal.md), to this sublist with the frozen masks. Choose $`h`$ by continuity so its change sum is a small fixed $`s>0`$. The expected number of departures on moving by uniform $`u\in[h,2h]`$ is at least $`s`$. A single change forces the count to fall outside the allowed set at one of the two locations. All other departures cost at most $`K'(K'-1)`$ for the number $`K'`$ of changes, hence $`O(s^{1+\gamma})+o(1)`$, impossible for small $`s`$.

## 6. The window law sees the same slow gap [uses 4–5]

At fixed $`\delta`$ the window probability of $`H`$ differs from $`|H|`$ by $`o(1)`$. Here is the smoothing proof. Expand the signed windows about $`b/(gq)`$ by a fixed factor $`L\ge1`$, dividing the density of each by $`L`$, counting all overlaps. Under the natural coupling the difference in time is $`O_{\delta,L}(1/(gN^2))`$. The original law has bounded density, so by the boundary count in §5 the probability of $`H`$ changes by $`o(1)`$.

The new density differs from one in $`L^2`$ by $`O_\delta(L^{-1/4})`$. Group by $`D_q`$, a bounded number of choices at fixed $`\delta`$. Each group is a constant $`O_\delta(1)`$ times the difference of two sums of enlarged centered interval indicators divided by $`L`$, with original half-width $`z_i/(Ngq)`$, $`i=1,0`$. Each reduced denominator appears for at most one $`q`$, since the projection under multiplication by $`g`$ has reduced order $`q`$. For a given denominator all its reduced fractions are used or none, since $`(b,qP_g)=1`$ depends only on $`(b,gq)`$. Apply the variance estimate of [Terminal overlap §3](terminal.md) to both centered sums, now with $`\psi(d)=L z_i d/(N gq)\le1/2`$ for large $`N`$. Their original means are $`O(1)`$. Use the triangle inequality and the fact that the new density integrates to one. First take $`N\to\infty`$, then $`L\to\infty`$ at fixed $`\delta`$. Thus some $`\rho>0`$ independent of $`\delta`$ leaves window probability at least $`\rho-o_N(1)`$ for $`H^c`$.

## 7. Remaining candidates [uses 4–6]

On $`H^c`$, except for $`o_N(1)`$ in window probability, at least one spanning winner lies among the labels in (3), since otherwise the slow count would equal the total count in $`\mathcal J_N`$. We show their total probability of even a possible span tends to zero along a sequence of $`\delta`$'s. The estimates below adapt Singleton §§10–12, retaining $`\beta(q)`$ as the sampling weight to cancel the unit loss. It suffices to treat the positive sign by reflection.

A hit at $`z=z_0`$ needs an integer $`k`$ with

```math
Ab\equiv-k\pmod{Bq},\qquad |k-z_0 A/N|\le Bq/N,\qquad
|k|\le K_1\delta B
```

for a fixed $`K_1`$. Indeed $`A\le K\delta NB`$ by (2). If $`k=0`$, then $`B\mid b,\ q\mid A`$, since $`(A,B)=1`$ and $`(b,q)=1`$. For $`B=1`$ this contradicts $`z_0>1`$. Otherwise $`B>P`$ and its primes are all unrestricted by the sampling, so $`B\mid b`$ costs $`1/B`$.

## 8. Zero displacement [uses 7]

Let $`T(A)=\sum_{d\mid A}d^{-1/4}`$. For each fixed $`r`$ we have $`\sum_{A\le X}T(A)^r\ll_r X`$, by expanding the majorant $`\prod_{p\mid A}(1-p^{-1/4})^{-r}`$ and averaging with Euler factors $`1+O_r(p^{-5/4})`$. For a fixed speed at most $`(K B)^{1/4} T(A)`$ orders can pay at zero displacement by counting $`A/q\le K B`$. Hence the cost per speed is $`O(B^{-3/4}T(A)/(\delta N))`$. On $`D\le B<2D`$, at most $`A_0N`$ distinct pairs $`(A,B)`$ occur, with $`A\le2K\delta ND`$. The sum of $`T(A)^8`$ there is $`O(\delta ND^2)`$. Hölder bounds the total cost by $`O(\delta^{-7/8}D^{-1/2})`$. Sum over dyadic $`D>P/2`$, obtaining $`O(\delta^{5/8})`$.

## 9. Nonzero displacement [uses 7]

Put $`h=(A,q)`$, $`D'=\prod_{p\mid D_q,\ p\mid B}p`$. A permitted $`k`$ is a multiple of $`h`$, coprime to $`D'`$. For each $`k`$ the congruence fixes $`b`$ modulo $`Bq/h`$, hence costs at most $`h/(Bq\beta(q)\beta(D'))`$. Restrictions from primes in $`D_q`$ outside $`B`$ are independent by CRT. Summing over $`0<|k|\le K_1\delta B`$ gives conditional probability $`O(1/(N\beta(q)\beta(D')))`$. Here $`B\ge1/(K_1\delta)`$. We use $`1/\beta(B)\ll\log\log(10B)`$, with an elementary derivation in Singleton §11.

On $`1/(K_1\delta)\le B\le\delta^{-4}`$, averaging over $`q`$ cancels $`1/\beta(q)`$ and gives cost $`O(\log(J+2)/N)`$ per label. On $`J=8^i`$ the dyadic $`B`$ bands meeting these ranges are disjoint for all large $`i`$. Their limiting fractions are summable. Along a subsequence the fractions times $`i`$ tend to zero, by divergence of the harmonic series. This makes the total middle cost vanish.

## 10. Large denominators and conclusion [uses 3–9]

For $`B>\delta^{-4}`$ and $`h\le B^{1/4}`$, count $`k/h`$ coprime to $`D'`$ by inclusion-exclusion. The count is $`O(\delta B\beta(D')/h+\tau(B))`$ since $`(h,D')=1`$. The error is absorbed since $`\delta B/h\ge B^{1/2}`$ and $`\tau(B)/\beta(B)\ll B^{1/4}`$ by the elementary divisor bound. This gives $`O(1/N)`$ per speed after averaging over $`q`$, costing $`o(1)`$ in the order of limits of (3).

For $`h>B^{1/4}`$, counting multiples of divisors in the $`q`$ range bounds their number divided by $`\delta N`$ by

```math
2\sum_{d\mid A,\ d>B^{1/4}}d^{-1}\le 2B^{-3/16}T(A).
```

Use the crude nonzero cost of §9 with $`\beta(D')\ge\beta(B)`$. On $`D\le B<2D`$ the 32nd moment as in §8 gives total cost $`O(D^{-1/8}\log\log(10D))`$ by Hölder. The dyadic tail vanishes.

This contradicts §6 along the chosen subsequence, proving (W). The argument uses the whole grid to bound the domain from below even when only an arbitrary subset was originally present. It gives no upper bound on the actual conditional mean, which can exceed one. The tests cover the signed geometry by reflection and the congruence calculation on finite positive windows. They do not check the asymptotic choice of bands.

## 11. An auxiliary grid can be chosen after the race [uses 1–10]

Let $`V`$ itself be any $`O(N)`$-size almost cover. Apply (W) to $`R=V`$ and **any** auxiliary $`g[1,CN]`$, with no requirement that those speeds occur in $`V`$. On times clearing that auxiliary grid, the distinct-center count of the original $`V`$ must have two consecutive positive values of positive lower mass as in §1. This holds uniformly in $`g`$ since the argument allows any sequence. In particular a single such auxiliary grid cannot capture all times of excess, even up to an error of $`o(1)`$.

One way to test this consequence without postulating independence is to put $`T(k)=k(k-1)(k-2)`$ for $`k\le4`$, $`T(k)=6k(k-1)-16(k-1)+1`$ for $`k\ge5`$. On the auxiliary survivor set $`F`$, an almost cover necessarily satisfies

```math
\liminf_N\int_F\big[T(X)-6X(X-1)+16(X-1)\big]\,dt>0.
```

Indeed the integrand is $`(X-1)(X-4)^2`$ through four and one afterwards. Only zero costs negatively. Use (W) with the set $`\{1,4\}`$. Neither the first moment nor the second moment here is replaced by a global one. Such replacements can fail even for the translated family. The unrestricted task would still need an argument controlling a statistic like this on some grid, and the ordinary ladder itself is an almost cover. Closed equality must ultimately be treated separately.

## 12. Real speeds [uses 1–10]

The same statement (W) holds for positive real steps and speeds, using limiting time density on the real line and counting distinct real centers. Here is the transfer. At each fixed $`N`$ partition $`R`$ by rational speed ratio. In each class write its speeds as positive integer multiples of one positive real base. Incommensurable classes can share only the real center zero, negligible in long-time density. Thus the count is the sum of the per-class elected counts, each a periodic interval test in its base time. Write all bases, the auxiliary step and exceptional speeds as integral linear forms on a vector $`w`$ of rationally independent coordinates by choosing a rational basis and clearing finitely many denominators. Long-time probabilities are Haar integrals on the corresponding torus. Each nonconstant fixed character averages to zero by direct integration, and the test boundaries have Haar measure zero since all the relevant linear forms are nonzero.

Round $`Lw`$ coordinatewise to integers for $`L\to\infty`$ with $`N`$ fixed. Positivity and distinctness are eventually preserved. The circle images on this torus converge weakly to Haar by the same character test, since every fixed nonzero integral linear form is eventually nonzero on the rounded vector. The within-class elections are unchanged. For a pair $`v',w'`$ from different classes in the integer projection, their reduced height goes to infinity, since a bounded subsequence would give a fixed rational limit ratio. The length where their shared centers cause a count discrepancy is at most $`2\gcd(v',w')/(N\max(v',w'))`$ by summing the shorter intervals there. Sum over the finitely many such pairs before increasing $`N`$. Choosing an integer approximation with total probability error below $`1/N`$ transfers any putative violation to integer lists. This proof concerns time density. It makes no assertion about preservation of isolated times by approximation.
