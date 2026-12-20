# THM_PRIME_NORMAL_SAMPLE

[THM_PRIME_NORMAL_SAMPLE](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses THM_GRID_INPUT]. Along sequences with $`N\to\infty`$ use uniform subpower tolerances $`\lesssim,\gtrsim,\asymp_*`$ and limiting exponents $`[u]=\lim\log_N u`$. Take at most $`N`$ distinct integers $`V\subset[Nh/2,Nh]`$, $`1\le h\le\sqrt N`$, and

```math
A=N^{a+o(1)}\le h,\quad a>0,\quad M=h/A,\quad T=N/M,\quad \sigma=1/(T A^2).
```

Assume on measure $`\gtrsim\sigma`$ there remain $`\gtrsim T`$ hits $`|vt-n|\lesssim1/h`$ after deleting all hits at one most populated center $`n/v`$. Exclude on every subsequence a centered progression $`\{bx+cy:|x|\le I,\ |y|\le J\}`$ with integral coefficients and indices, $`(2I+1)(2J+1)\lesssim N`$, containing $`\gtrsim N`$ labels.

Step 2 [uses Step 1]. On a subsequence there is an integer $`g`$ with $`[P]>1/3`$ for $`P=M/g`$. Fix **any** $`0<\gamma<a`$, set $`B=N^\gamma`$, $`R=P B`$, $`Q=T/B`$. For every family of $`\gtrsim R`$ primes in $`[R,2R)`$ one of the following holds after passing to a further subsequence.

* Some interval $`[D_*,2D_*)`$, $`D_*\asymp_*Q`$, admits $`\gtrsim N`$ distinct moduli each supporting a nonprincipal character with absolute sum there $`\ge\sqrt{D_*}N^\xi`$ for fixed $`\xi>0`$. The moduli are labels in $`V`$ divided by $`g`$ and a further common subpower integer.
* There are $`\gtrsim N^2R`$ distinct records

```math
m_1x+m_2y+p z=0,\quad x,y,z\in V\text{ distinct},\qquad
|m_1|,|m_2|\asymp_* R,\quad p\text{ a chosen prime}.
```

They have $`(p,m_1m_2xy)=1`$, and $`(x,y)=(x,y,z)=gG`$ for one common integer $`G\lesssim1`$. In particular their normals are primitive. The records arise in complete triples as specified in Steps 11–13.

Step 3 [uses THM_LIFT_TAIL]. Use $`V_g=\{v/g:v\in V,\ g\mid v\}`$. Choose a sample as in Step 1 on $`V_g`$, with the same $`T,h,\sigma`$ and maximal limiting exponent of $`g`$. This exists by diagonal selection, since $`g\le Nh`$. The raw tail with the actual list size forces $`|V_g|\gtrsim N`$. Consequently $`N'=\min(N,\lfloor Nh/g\rfloor)\asymp_*N`$ and $`|V_g|\le N'`$. In THM_GRID_INPUT use height parameter $`(Nh/g)/N'`$ and multiplier length $`h`$. Its progression would give a forbidden one by multiplication by $`g`$, so $`[P]>1/3`$.

Step 4 [uses Steps 1,3, THM_GRID_INPUT]. Retain lists of $`\asymp_*T`$ hits at distinct centers on measure $`\asymp_*\sigma`$. We may require each content $`(v,n)\lesssim1`$. Indeed group denominators by $`f=(v,n)\in[F,2F)`$. There are $`\lesssim N`$ denominators, each with a hit at width $`\lesssim1/(hF)`$. Distinct centers retain distinct hits in this list. The raw tail at $`\gtrsim T`$ bounds this measure by $`\lesssim\sigma/F^2`$. Discarding groups above a slowly vanishing positive exponent proves the assertion.

Step 5 [uses Step 4]. Write $`Y=Nh/g`$, $`X=Yh`$. At time $`t`$, take an ordered pair of these hits $`(v,n),(w,l)`$ with $`\Delta=vl-wn\ne0`$. For each chosen prime $`p`$ not dividing $`g`$, omit hits with $`p\mid v`$. For all but a vanishing fraction of the primes, $`\gtrsim T`$ hits remain, since each label and $`g`$ lose boundedly many primes. Group remaining hits by $`n/v`$ modulo $`p`$. Since $`R/T=M^2 B/(gN)`$ saves a power, Cauchy gives $`\gtrsim T^2/R`$ ordered distinct pairs per such prime with $`p\mid\Delta`$. Thus $`\gtrsim T^2`$ marked pairs occur at each time. Any pair has boundedly many marks by $`|\Delta|\lesssim Y/h=QR`$.

Step 6 [uses Steps 3–5]. We can retain $`\gtrsim T^2`$ marked pairs on measure $`\gtrsim\sigma`$ with a common exact $`(v,w)=G\lesssim1`$. To see this, suppose many have $`(v,w)\ge N^\eta`$ for some fixed $`\eta>0`$. For each possible divisor $`d\ge N^\eta`$ let $`T_t(d)`$ count hits with $`d\mid v`$. Since $`\sum_d T_t(d)\lesssim T`$ and the pairs are bounded by a constant times $`\sum_d T_t(d)^2`$, some $`d`$ has $`T_t(d)\gtrsim T`$. If $`N_d`$ counts labels of $`V_g`$ divisible by $`d`$, the measure for this $`d`$ is $`\lesssim \sigma(N_d/N)^2`$ by the raw tail, while $`\sum_d N_d\lesssim N`$. Thus the choices with $`N_d\le N^{1-\kappa}`$ are negligible for any fixed $`\kappa>0`$. The remaining $`d`$ number at most a subpower on taking $`\kappa\to0`$ slowly. One such $`d`$ works on measure $`\gtrsim\sigma`$, contradicting maximality of $`g`$ by passing from $`t`$ to $`dt`$ and dividing the labels by $`d`$. Hence discard large gcds and pigeonhole, allowing $`\eta\to0`$ slowly.

Step 7 [uses Steps 4–6, THM_LIFT_TAIL]. Keep only hits with $`G\mid v`$ and pass to time $`Gt`$ and labels $`v/G`$, retaining one good preimage per image point. Rename the new labels $`v,w`$, the time $`t`$, the lists $`S_t`$, the time set $`E`$, the determinant $`\Delta`$, and $`Y=Nh/(gG)`$, $`X=Y h`$. A center is multiplied by $`G`$, hits and projective congruence of the marked pair persist since $`p\nmid G`$, and $`(v,w)=1`$. The time set still has measure $`\gtrsim\sigma`$ by Haar invariance and $`\lesssim\sigma`$ by the raw tail.

Step 8 [uses THM_LIFT_TAIL]. For any such lists on measure $`\asymp_*\sigma`$, pairs with $`|\Delta|\le (Y/h)N^{-\eta}`$ for fixed $`\eta>0`$ cannot occur $`\gtrsim T^2`$ times per row on measure $`\gtrsim\sigma`$. Otherwise a single center in each such row has $`\gtrsim T`$ centers within $`O(N^{-\eta}/X)`$, since the labels are comparable. Those central points cover the original rows at radius $`\lesssim1/X`$. A separated selection gives $`\gtrsim\sigma X`$ disjoint intervals of length comparable to $`N^{-\eta}/X`$ supporting $`\gtrsim T`$ distinct centers at width $`O(N^{-\eta}/h)`$. The raw bound there is $`\lesssim\sigma N^{-2\eta}`$, a contradiction. This calculation applies with any polynomial width and height scales for which the level beats the mean and one by fixed powers and the measure has the corresponding cubic order.

Step 9 [uses Steps 5–8]. Restrict to $`|\Delta|\asymp_*QR`$. For each marked pair put $`q=|\Delta|/p\asymp_*Q`$. There is a unique $`j\bmod q`$ with $`q\mid n+jv,\ q\mid l+jw`$ by Bézout and $`q\mid\Delta`$. Write $`L_{q,j}`$ for the number of all successes in $`S_t`$ at that digit. By Step 2 of [Renewal](THM_RATIONAL_RENEWAL.md), the sum of $`L_{q,j}^2`$ over $`L_{q,j}\ge2`$ is $`\lesssim T^2`$. Those branches with $`L_{q,j}\le B N^{-\eta}`$ cost $`\lesssim B N^{-\eta} QT`$ by summing first powers over $`q,j`$ using the content bound. Select dyadic bands with

```math
L_{q,j}\asymp_* B C,\qquad C\gtrsim1,
```

carrying $`\gtrsim\sigma T^2`$ marked pairs in integrated count. Require $`\gtrsim L_{q,j}^2`$ marked pairs in each selected branch by the square bound.

Step 10 [uses Steps 7–9, THM_CONTACT_ENERGY]. At $`u=(t+j)/q`$ the selected successes give $`\asymp_*BC`$ hits at width $`\lesssim 1/(h Q)`$. Write $`F`$ for a dyadic count of returns to $`u`$, $`BC U`$ for a dyadic union size as in [Contact Energy, Steps 6–7](THM_CONTACT_ENERGY.md). Retain the integrated lower bound. This gives a set $`Z`$ of these $`u`$ with

```math
\sigma Q/(C^2 F)\lesssim |Z|\lesssim \sigma Q/(C^3 U^3),\qquad U\gtrsim1.
```

The upper bound is by the raw tail. If $`F/C`$ grows by a power then $`F/(CU)`$ also does. Contact Energy Steps 8–10 give the first alternative. Indeed the only use of maximal amplitude there is to derive this last power gap. Use $`D\asymp_*Q`$, $`J=X\sigma T/N=M^2/(gG)`$ and $`JD/Y\asymp_*1/(AB)`$. The earlier steps used solely for that energy calculation are bins and sublist pruning in Steps 3–4 there, valid unchanged on these lists. One may discard hits from large $`|U_v|`$ in the coincidence count exactly as in Step 8 there, using the same bound on the integrated pair loss. If $`q`$ ranges over subpower factors, select one dyadic $`q`$-band first.

Step 11 [uses Step 10]. Otherwise $`F\asymp_*C`$, $`U\asymp_*1`$, and $`|Z|\asymp_*\sigma Q/C^3`$. Select $`\gtrsim |Z| X Q`$ points of $`Z`$ separated by $`1/(XQ)`$. Each has a list of $`\asymp_*BC`$ distinct-center hits at width $`\lesssim1/(hQ)`$ from one branch carrying $`\gtrsim(BC)^2`$ ordered marked pairs. Here

```math
|Z|X Q (BC)^3 \asymp_* N^2 R.
```

Step 12 [uses Steps 8,11]. We may require that each point retained supplies $`\gtrsim(BC)^3`$ ordered triples from its list, with a marked first pair and all three determinants of order $`\asymp_*R`$. Indeed before the separated selection, apply Step 8 to these lists on $`Z`$, with level $`BC`$, inverse width $`hQ`$, scales $`Y,XQ`$ and measure $`\asymp_* (N/(hQ))^2/(BC)^3`$. Discard the negligible pairs with smaller determinants and all triples using them, then select separated points. For each triple take the cross product of the label vector and the vector of lifted numerators. Its third entry equals $`\Delta/q=\pm p`$. Choose overall sign to make it positive.

Step 13 [uses Steps 11–12]. The number of triples at a point with primitive height below $`(BC)^{1/4}`$ is $`\lesssim(BC)^{2+3/4}`$, since the first two labels and a normal with all entries nonzero determine the third label. After their deletion, each retained normal is primitive. Otherwise the common divisor is $`p`$ and the primitive height is subpower. As the first two labels are units modulo $`p`$, neither remaining coefficient is divisible by $`p`$. A fixed ordered pair of labels and signed determinant fixes both lifted numerators up to joint translation by the labels, by coprimality. Thus only $`\lesssim1`$ separated points can produce one given record. Uniformly bounded choices of overall sign and ordering do not affect the count. Multiply all labels back by $`gG`$ to conclude.

Step 14 [uses Steps 2,13]. Suppose the first alternative is excluded on every subsequence for this $`\gamma`$. For each $`\nu>0`$, except for $`\le R N^{-\eta}`$ primes of $`[R,2R)`$ with some fixed $`\eta>0`$, every prime there supports at least $`N^{2-\nu}`$ primitive records as in Step 2, allowing $`G\le N^\nu`$ and $`R N^{-\nu}\le |m_i|\le R N^\nu`$. Otherwise the offending primes would form a family of size $`\gtrsim R`$ on a subsequence, contradicting the second alternative.

Step 15 [uses Step 2]. The character alternative requires $`\gtrsim A g N^{2\xi-\gamma}`$ distinct primitive conductors. Indeed a nonprincipal character modulo $`v'`$ induced from a primitive character modulo $`f`$ has interval sums of size $`\lesssim\sqrt f`$. To see this, the primitive character sums to zero over a period. Its unnormalized finite Fourier coefficients vanish at nonunit frequencies $`k`$, by multiplication by a unit equal to one modulo $`f/(f,k)`$ on which the character is nontrivial. Such a unit exists by primitivity and surjectivity of unit reduction. On unit frequencies the magnitudes agree by change of variable, hence equal $`\sqrt f`$ by Parseval. An interval has Fourier coefficients of sum of absolute values $`O(f\log(2f))`$ on a single period by the geometric series bound. Completion gives the estimate for the primitive character. Inclusion-exclusion over prime factors of $`v'`$ outside $`f`$ costs subpowers. Thus $`f\gtrsim Q N^{2\xi}`$, each such $`f`$ divides $`\lesssim Nh/(g Q N^{2\xi})`$ of the distinct moduli, and $`Q/h\ge A/B`$ gives the claim.
