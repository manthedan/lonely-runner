# [THM_COMMON_SIEVE](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [all conductors]. Let $`V_n\subset[1,5n/2]`$ be distinct, $`|V_n|\le n+o(n)`$, $`p_n(V_n)=o(1)`$, with Case 1 profile $`f`$. There is an absolute $`\epsilon>0`$, a dyadic interval $`I`$ compactly inside $`(5/4,2)`$ or $`(2,9/4)`$, and an odd $`c\bmod4`$ with

```math
\int g\,dm\ge\epsilon,\qquad d(A)\ge\epsilon,\qquad
g(r)=1_{r\equiv c\bmod4}\int_I(1-f(x,r))\,dx,\qquad A=\{g>0\}. \tag{1}
```

Here $`d`$ is from [Sieve Hull](LEM_SIEVE_HULL.md). Thus **one common increasing test** of a coprime partner's prime avoidances has bias at least $`\epsilon/4`$ for almost every such omission. For every $`H>0`$ and all large $`P`$ the limiting fraction relative to $`n`$ of omissions in this cell avoiding all primes through $`P`$ is at most $`\exp(-P^H)`$. This applies even if very small positive-density sets of omissions are allowed at each conductor.

Step 2 [uses THM_HIDDEN_HOLES Step 2]. Otherwise take profiles $`f_j`$ failing (1) at $`\epsilon_j\downarrow0`$ with limit $`f`$ again realized by actual Case 1 sets. Write $`R_c,R,S,Y_c,Y`$ for this limit as in THM_HIDDEN_HOLES Step 3. At any $`y\in Y_c`$, or 2 approached by $`Y_c`$ from one side, choose arbitrarily small allowed dyadic intervals in that class near $`y`$ of positive omitted mass. At any fixed such interval, $`\int g_j>\epsilon_j`$ eventually, using $`f_j`$ to define $`g_j`$. Thus for these profiles we may make $`\|G_\nu-1\|_1`$ arbitrarily small with $`\nu`$ supported on $`\{g_j>0\}`$. By Sieve Hull (1) we may in addition take $`r`$ in a single unit class modulo $`M`$, for any fixed $`M`$ divisible by 4, choosing it after taking $`j`$ sufficiently large.

Step 3 [integer lifting]. On the realizing sets for $`f_j`$, weight omitted $`q`$ in this interval by $`w(q)/n`$, where $`w`$ is a nonnegative bounded cylinder function supported on that unit class. We can choose it to approximate the density $`d\nu/dm`$ by $`w g_j\rho`$ in $`L^1(m)`$ arbitrarily well, by truncation and cylinder approximation with respect to $`g_j\rho\,dm`$. The resulting weighted coprime count

```math
C_n(v)=\sum_q \frac{w(q)}n\,1_{(q,v)=1}
```

then has mean absolute difference from one on $`1\le v\le 4n`$ at most $`\|G_\nu-1\|_1`$ plus arbitrarily small errors for large $`n`$. Indeed impose coprimality only at primes through a fixed $`B`$. For each residue of $`v`$ modulo their product use weak convergence of the omitted $`q`$ and the equidistribution of $`v`$ over the residues. Removing this cutoff costs $`O(\|w\|_\infty\sum_{p>B}p^{-2})`$ on both sides by counting positive multiples or Haar independence. The limiting full function differs from $`G_\nu`$ in $`L^1`$ by at most the density approximation error, by integration over $`s\in P_r`$. Also $`\sum_q w(q)\rho(q)/n`$ tends to $`\int w g_j\rho`$ by the same tail estimate.

Step 4 [diagonal]. Let intervals shrink, $`M`$ tend through factorials, and all errors tend to zero, choosing each $`n`$ after all these parameters. Then $`q/n\to y`$ uniformly on the support, the $`q`$ tend in marks to a unit $`s`$ uniformly after extraction, and

```math
\sum_{v=1}^{4n}|C_n(v)-1|=o(n),\qquad
\sum_q w(q)\rho(q)/n=1+o(1). \tag{2}
```

The actual sets on the diagonal still realize $`f`$ by fixing an increasing set of weak tests. By THM_RIGHT_CONTACT Step 7 and THM_HIDDEN_HOLES Step 5 the weighted total of $`J_q`$, and in the left case of failures of THM_HIDDEN_HOLES (4) restricted to $`(q,v)=1`$, is $`o(n)`$. In fact their unweighted totals are $`o(n^2)`$ with parameters fixed. Any error $`O(2^{\omega(q)})`$ per denominator is also $`o(n)`$ in weighted total. We always choose the diagonal so these errors survive the factor $`\|w\|_\infty`$. Probabilities need not be normalized by $`\sum_q w(q)/n`$.

Step 5 [left folds]. On the left use the midpoint comparison for $`v\equiv c\bmod4`$ only on $`(q,v)=1`$. Both its midpoint and signed difference preserve coprimality because $`q`$ is odd. Likewise a representative $`h+kq`$ of a signed residue coprime to $`q`$ is coprime. Thus testing these comparisons on position intervals, changing variables separately in each term and summing the weights gives exactly THM_HIDDEN_HOLES Step 6. In detail each image is an interval in a fixed residue class, with limiting endpoints and class uniform in $`q`$ because $`q/n\to y`$ and $`q\to s`$. Replacing the intervals by their limiting versions costs $`o(n)`$ by (2) on their boundary neighborhoods. The resulting terms weighted by $`C_n`$ differ from unweighted counts by $`o(n)`$, again by (2). This includes the two-sided difference split at zero and arbitrary fixed cylinders in the fold at 2. Hence the midpoint, both parity folds and exclusion of a left approach to 2 all hold.

Step 6 [coprime right telescope]. For each $`q=2n+D`$ in a right test use THM_RIGHT_CONTACT Steps 1–6 with $`0<D<n/4`$. Restrict all signed residues to units modulo $`q`$ and denote by $`V^*`$ the labels coprime to $`q`$. Let $`E^*,M^*`$ restrict $`E,M_q`$ there to coprime $`v`$, and $`T^*`$ restrict $`T`$ to coprime $`h`$. For $`D\le L\le2D`$ one has

```math
E^*(L)\le M^*(L)+T^*(D)+J_q+|V^*|-\varphi(q)/2
  +\#\{1\le h\le D:h\text{ odd},(h,q)=1\}. \tag{3}
```

Indeed doubling permutes the units, so the signed sum is $`|V^*|-\varphi(q)/2`$. Negative charges at $`2h`$ can still use $`3h\in V`$ even when $`3h`$ is not a unit. Every odd charge is coprime, since its argument is $`h`$ or $`q-2h`$. The same even telescoping and injection therefore give (3). Its final three terms after $`J_q`$ sum to $`|V^*|-n\rho(q)+O(2^{\omega(q)})`$ by inclusion-exclusion, and their weighted sum is at most $`o(n)`$ by (2).

Step 7 [approach to 2]. If $`y=2`$ from above, the total number of negative charges at coprime residues is at most $`J_q+O(D\rho(q)+2^{\omega(q)})`$ by THM_RIGHT_CONTACT Steps 2–5 and inclusion-exclusion. Hence the weighted total of absolute signed remainders on those residues is $`o(n)`$, using their signed total in Step 6. Repeat THM_HIDDEN_HOLES Step 7 with $`(h,q)=1`$. The three reflected labels $`q-h,q-2h,q-4h`$ there are all coprime to $`q`$, so their weighted failures total $`o(n)`$ by (2) on the left saturation interval, changing variables injectively. Thus on an interval of even $`h`$ of positive scaled length both $`2h,4h`$ are absent except on $`o(n)`$ inputs by (2), contradicting the pure test there.

Step 8 [positive widths]. Now let $`a,b`$ be the left and right odd saturation widths. THM_BINARY_CONTACT Step 6 uses only Step 5's midpoint and folds, giving $`a\ge\min(b,1/4)`$. If $`0<b<1/4`$ apply (3) at $`y=2+b,\ L=2D`$. By (2) and $`q-v`$ coprime the weighted $`M^*`$ term is $`o(n)`$. Since $`3h\le5n/2`$ in $`T^*`$, its weighted total is at most $`(b-1/6)_+ n+o(n)`$ by (2) on $`h`$. The left side has weighted total at least $`bn/3-o(n)`$ by the disjoint pure pairs of THM_HIDDEN_HOLES Step 8 and (2) on $`v`$. This is impossible. Therefore both widths are at least $`1/4`$, contradicting THM_HIDDEN_HOLES Steps 9–11 and proving (1).

Step 9 [uses Sieve Hull Steps 3–6]. The asserted common bias and rate follow with $`\lambda=\epsilon/2`$ by testing a fixed finite-prime restriction and using $`0\le g\le1_A`$. In particular if positive-density omissions on each of the specified intervals and classes persist outside every finite prime list with totient ratios bounded below by a fixed positive constant per interval and class, Case 1 is impossible. The coprime_contacts oracle verifies 5,920 finite comparisons (3), including 2,960 equalities and 2,424 prime-denominator comparisons.
