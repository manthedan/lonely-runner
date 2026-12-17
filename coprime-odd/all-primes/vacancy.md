# A common vacancy estimate

[Main results and proof index](../README.md)

This final argument is common to the [full prime power](../axis/), [smaller primes](../axis/small/), [projection](../axis/hidden/), [repeated seven](../seven/) and [fixed comparison prime](README.md) proofs. It uses only the angular and row estimates of those arguments. In the fixed comparison case let $`\ell`$ have its value from the supplement. In the other cases set $`1/\ell=0`$, including in a sequence where primes two modulo three are eventually larger than each fixed constant. Then use $`h=809`$ for the arithmetic bounds of [Section 2 of the supplement](README.md#2-reciprocal-sums), which apply eventually.

Take $`G_0=G`$ when no prime digits have been projected out. Let $`a`$ be the exponent of $`p`$ in the chosen Fourier character order. Compose $`\phi`$ with the projection from $`G`$ and let $`m`$ be the order of the character $`\phi/p`$. The map

```math
\psi=m\phi/p\bmod m:G\to\mathbf Z/m
```

is a surjection. We have $`\nu_p(m)=a`$ because the character factors through $`G_0`$ and is nontrivial on its order-$`p`$ subgroup. In particular $`p\mid m`$.

## 1. Selected points

For all directions other than a simple thirteen, select the points of $`A`$ above admissible labels, with the cutoffs $`.145,.087`$ on $`\gamma'_x`$. For a simple thirteen use the same selection as [in the smaller-prime argument](../axis/small/thirteen.md#6-the-exceptional-mass). Explicitly, require $`\gamma_x\le.208`$, and at vertical coordinate $`j=0`$ require also $`\gamma_x\le.09`$ if $`7\nmid x`$, or $`\|\phi(g)/13\|\ge1/4`$ if $`7\mid x`$. The selection is symmetric. Every selected point $`g`$ satisfies

```math
\|\phi(g)/p\|\ge1/4,\qquad
\rho(g)=\prod_{q\mid\gcd(g,n)}(1-1/q)>.731. \tag{1}
```

Moreover $`\rho(g)>.782`$ unless $`p`$ is simple and $`p\mid g`$. Indeed before the possible simple-prime factor the lower bounds are $`\min(.855,(6/7)\cdot.913)>.782`$ under the usual cutoffs, and $`.792`$ at a simple thirteen. These give (1) after allowing the factor $`18/19`$ or $`12/13`$, respectively.

We claim the unselected mass relative to $`G`$ is strictly less than

```math
e+\frac5{21\ell},\qquad e=.0014. \tag{2}
```

Under the usual cutoffs its upper bound is

```math
\frac{3B_h(.145,.087)+.00002}{7}.
```

Indeed at seven this uses the original mean excess beyond three, at most $`.00002`$. At $`p\ge13`$ use $`(k+1)/p<3/7`$ and the mean excess beyond $`k+1`$ from the corresponding marker bound, divided by $`p`$.

At a simple thirteen omit thirteen in the arithmetic bounds. On the subgroup $`j=0`$, $`7\mid x`$, of index $`91`$ in $`G`$, the character $`\phi/13`$ is uniform on a grid of order

```math
d=m/\gcd(91,m).
```

Any additional losses on this subgroup after the $`.208`$ cutoff must have norm strictly between $`2.95/13`$ and $`1/4`$. On the positive half of the grid this costs a fraction of the full grid at most

```math
\frac{.30}{13}+\frac{.75}{49}.
```

For $`d\ge49`$ this follows by counting between the endpoints, since the fractional part of $`d/4`$ is at least $`1/4`$. For $`d<49`$ the possible orders are $`1,7,19,29,31,37,41,43,47`$, since thirteen is simple. The [checker](verify.py) verifies the bound for these by counting. Therefore the total unselected mass is at most

```math
\frac{5R_h(.208)+.00001}{13}
  +\frac6{91}F_h(.09)
  +\frac2{91}\left(\frac{.30}{13}+\frac{.75}{49}\right).
```

Both estimates give (2) by the range check. When $`h=809`$ both are strictly below $`.00136`$. The proof of (2) uses only the displayed tail bounds, the cutoffs and the mean excess. For example with $`h=29,101,401`$ the respective upper bounds in the usual case are below $`.00356,.00184,.00136`$, and at a simple thirteen below $`.00274,.00159,.00137`$.

## 2. Exterior and interior counts

Write $`m=3K+\epsilon`$ with $`\epsilon=1,2`$. In units of a full fiber of $`\psi`$ write $`V`$ for vacancy in $`I_m=[K+1,m-K-1]`$ and $`L`$ for occupied mass outside. Then

```math
\Delta=L-V\ge\frac{3-2\epsilon}{3}+\frac{m}{3\ell}-o(m)
  \ge\frac13+\frac{5m}{21\ell}-o(m). \tag{3}
```

For $`\epsilon=2`$ and $`\ell`$ fixed and finite, some prime two modulo three divides $`m`$, distinct from $`p`$, so $`m\ge7\ell`$. This proves the second inequality in this case. There are no error terms in the finite case. For a fixed comparison prime the positive term linear in $`m`$ implies $`\Delta>1/3`$ eventually. With the convention $`1/\ell=0`$, the second inequality in (3) instead follows because $`\epsilon=2`$ requires $`m\to\infty`$ along those terms, so the loss of $`2/3`$ is $`o(m)`$. In the finite case with no comparison prime $`\epsilon=1`$.

Suppose $`V\ge.04m`$. Let $`u_c`$ be the occupied mass at either exterior label $`K-c,m-K+c`$, equal by symmetry. By (2) and (3) some selected point lies outside $`I_m`$. Let $`M`$ be the greatest distance $`c`$ of a selected point there. By (1), $`K-M\ge m/4`$, which implies $`4M\le K-\epsilon-1`$ since $`K-\epsilon`$ is odd. By the strict slack in (2) we can absorb the error in (3) to give

```math
V\le 2\sum_{c=0}^M u_c+em-1/3,\qquad
(.04-e)m\le2M+5/3. \tag{4}
```

Use the [local pair and counting estimates](../../coprime-middle/local.md#1-pairs-and-counts). At distance $`M`$ maximize $`\eta`$ over **all** occupied lifts there, where $`\eta`$ is the product in (1) restricted to primes of $`n`$ outside $`m`$. By symmetry take such a lift at $`K-M`$. Write

```math
g=\operatorname{rad}\gcd(3M+\epsilon,m),\qquad
\rho=\eta\prod_{q\mid g}(1-1/q).
```

This $`\rho`$ is the primitive partner proportion for the chosen lift. It is at least the product of the selected point at that distance, so it satisfies the lower bounds in (1). In particular $`\rho>.782`$ if $`g=1`$ or $`g=7`$. Indeed a simple prime here is at least thirteen. If such a prime divides the original point it divides the image label modulo $`m`$, hence divides $`g`$.

Put $`H(t)=\Pr(\eta(z)\le t)`$ over the uniform lifts of a label, as in the local theorem. Maximality gives $`u_M\le H(\eta)`$. We have

```math
V\ge 2\sum_{c=0}^M u_c-2(M+1)
+(3M+\epsilon)\rho+\eta 1_{\{g=1\}}+J,\qquad
J=\begin{cases}
  0&g=1,\\
  2(1-H(\eta))&g>1.
\end{cases} \tag{5}
```

In detail, the first pairs (2) of the local theorem give $`\eta A(M)`$ vacancies at indices through $`M+\epsilon-2`$ from the two ends, using its notation for the counts. The pairs (8) there give $`2(u_c+\eta-1)`$ at indices $`M+c+\epsilon-1`$ for the $`C(M)`$ allowed values $`0\le c\le M`$. Use $`2(u_c-1)`$ for the others. When $`g>1`$, the value $`c=M`$ is omitted, so its bound improves by $`2(1-H(\eta))`$. The intervals are disjoint by $`4M\le K-\epsilon-1`$. The identity (3) of the local theorem gives (5). This argument uses maximality of $`\eta`$ only at the chosen distance.

## 3. Numerical contradiction and local conclusion

Combining (4)–(5) gives

```math
(3M+\epsilon)\rho+\eta 1_{\{g=1\}}+J-2(M+1)+1/3
  \le em<.073(M+5/6). \tag{6}
```

Here are all comparisons, also checked by [verify.py](verify.py).

* For $`M\ge9`$, the factor $`\rho>.731`$ alone contradicts (6).
* For $`g=1`$, we have $`\eta=\rho>.782`$, sufficient for $`M\ge1`$. If $`M=0`$ then $`2u_0\ge.0386m+1/3`$ by (4). Since $`m\ge7`$, this gives $`u_0>.28`$ and thus $`\eta>.90`$ by [the distribution estimate (5)](../../coprime-middle/local.md#2-the-furthest-occupied-lift-with-moderate-z), again sufficient.
* Otherwise $`2\le M\le8`$ and $`g`$ is a single prime since $`3M+\epsilon\le26`$. If $`\eta\le.90`$, then $`J\ge1.44`$, sufficient with $`\rho>.731`$. If $`.90<\eta\le.98`$, then $`J\ge.44`$. We have $`\rho>.782`$ for $`g=7`$, and $`\rho>.90\cdot12/13`$ when $`g\ge13`$, both sufficient. Finally $`\eta>.98`$ gives $`\rho>.84`$, sufficient even without $`J`$. At $`M=2`$ this last lower bound gives a left side above $`.2133`$, while the right side is below $`.207`$.

Thus $`V<.04m`$. For a fixed finite comparison prime, use [the local theorem](../../coprime-middle/local.md) through §3. Its density hypothesis is used there to obtain its inequality (1), namely $`\Delta\ge1/3`$ at $`\epsilon=1`$ and $`\Delta\ge0`$ at $`\epsilon=2`$. Both hold here, and $`L>0`$, by (3). Consequently the positive-distance contradiction (9) there and then the endpoint contradiction apply directly. This use of the proof works for every $`m`$, bounded or growing, even after the deletion of $`o(n)`$ points. It proves both assertions of the supplement.

## 4. The case of a growing or absent comparison prime

In the finite case with no comparison prime, every factor of $`n`$ is one modulo three. A counterexample to $`|A|\le(n-1)/3`$ would give $`\mu A\ge1/3`$. Now $`V<.04m`$ and the [local theorem](../../coprime-middle/local.md) contradict this by integrality.

In the sequential case, if $`m`$ stays bounded on a subsequence we can fix it by extraction. It has $`\epsilon=1`$, and $`L-V\ge1/3-o(1)`$. The same local proof excludes this. With $`V\le L`$ the proof of (9) there goes through with its right side increased by $`o(1)`$. The strict contradictions have positive margin for every fixed positive distance. At distance zero the three endpoint bounds there on $`L-V`$ are $`.30`$, $`2\cdot.28/39+.31`$ and $`2/39+.20`$, all strictly below $`1/3`$.

Thus $`m\to\infty`$. Call a lift good if $`\rho\ge.7`$. By [Section 2 of the local theorem](../../coprime-middle/local.md#2-the-furthest-occupied-lift-with-moderate-z), the total mass at positive distances in lifts which are not good is at most $`V/40`$, independently of the density comparison. Let $`M'`$ be the largest positive distance of a good occupied lift, or zero in the absence of such a lift. Then

```math
V-o(m)\le L\le 2(M'+1)+V/40.
```

For $`M'>0`$ the proof of (7) in that theorem gives $`4M'\le K-\epsilon-1`$ using $`V<.04m`$ alone. Apply (5) above at $`M'`$ with the best lift at that distance and discard $`J`$. Using the tail bound $`V/40`$ gives

```math
V\ge L-V/40+.1M'-2.
```

Hence $`.1M'\le V/40+2+o(m)`$, also true at $`M'=0`$. Combining these two estimates gives $`V=o(m)`$ and $`L=o(m)`$. Thus the normalized symmetric difference from $`\psi^{-1}(I_m)`$ tends to zero, even after restoring the points deleted by removal.

The original Fourier character is now determined. Write $`\theta=\psi/m`$ in additive notation. The transform of the pullback vanishes off the cyclic group generated by $`\theta`$, and for $`0<|j|\le m/2`$ the magnitude at $`j\theta`$ is

```math
\frac{|\sin(\pi j |I_m|/m)|}{m|\sin(\pi j/m)|}.
```

At $`|j|=2`$ this tends to $`\sqrt3/(4\pi)<.14`$. At $`3\le |j|\le m/2`$ the upper bound $`1/(m\sin(3\pi/m))`$ tends to $`1/(3\pi)`$. Since the Fourier coefficients of $`1_A`$ differ from these coefficients by $`o(1)`$ uniformly, the hypothesis forces the original character to be $`\pm\theta`$ eventually. Both signs give the same set. This also gives the conclusion along the full sequence. Any subsequence on which it fails would admit the further subsequence just proved to satisfy it.
