# THM_TRANSVERSE_SPECTRUM

[THM_TRANSVERSE_SPECTRUM](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_TRANSVERSE_SPECTRUM]. Use $`\lesssim,\asymp_*`$ for subpower losses along polynomially bounded data. For fixed

```math
0<\alpha<1/2,\quad \beta\ge0,\quad \Delta=1-\alpha-\beta>0,\quad
0<\tau<\min(\alpha,\Delta)/10,\quad 0<u<\min(\alpha/10,\Delta/1000,(1-2\alpha)/10)
```

take $`W_i\asymp_*W=N^\alpha`$, $`Y=Nh,\ h\ge1,\ h\asymp_*N^\beta`$, $`D=N^u`$. Use lists of at most $`N`$ distinct integers $`V_1\subset[1,Y]`$, $`V_2,V_3\subset[Y/2,Y]`$ and subpower complex coefficients. Put

```math
F_i(t)=N^{-1}\sum_{v\in V_i} c_{i,v}e^{2\pi i vt},\qquad
G_i(t;L)=\sum_m \psi_i(m/L) F_i(mt).
```

For $`i=2,3`$ take smooth profiles supported in a fixed compact subset of $`\mathbb R\setminus\{0\}`$, each fixed derivative bounded by a subpower. Put $`R_i=G_i-Z_i`$ where $`Z_i`$ consists of the labels divisible by $`q`$ if

```math
\|t-a/q\|\le N^\tau/(YL),\quad (a,q)=1,\quad q\le h L N^\tau,
```

and is zero otherwise. For $`L=W_i/b`$ with $`1\le b\lesssim D`$ these arcs are disjoint since $`hL N^{3\tau}/N`$ saves a power.

Step 2 [uses Step 1]. Take $`k\ge1`$ fixed disjoint pools of primes at respective scales $`N^{d_i+o(1)}`$, $`d_i>0`$, $`\sum_i d_i=u`$. Let $`d`$ range over all products of one prime per pool. For now $`V_2,V_3`$ are coprime to every pool prime. Write

```math
H_d(t)=\sum_{\substack{|m|\asymp_*W_1\\d\mid m}}\zeta_{d,m}F_1(mt),\quad
B_d(t)=\sum_{b\mid d}\mu(b)R_2(bt;W_2/b),\quad
\mathcal S(t)=\sum_d H_d(t)B_d(t),
```

with any subpower scalar coefficients. Write $`R_3(t)=R_3(t;W_3)`$. Assume for a fixed $`\kappa>0`$ that neither $`V_2`$ nor $`V_3`$ has $`\ge N^{1-\kappa}`$ labels in any centered integral progression of rank two and volume $`\le N^{1+\kappa}`$.

Step 3 [uses Steps 1–2]. There are $`\theta,c>0`$ depending only on $`\alpha,\beta,\tau,u,\kappa`$ such that if $`\zeta_{d,m}=0`$ for $`P^+(|m|)>N^\theta`$, then

```math
\int |R_3|\,|\mathcal S|\le (W/N)N^{-c}. \tag{1}
```

Here $`P^+`$ is largest prime factor. The conclusion includes arbitrary separate signs and subpower multiplier windows. One can first fix $`u`$, obtain $`\theta`$, then use arbitrarily many fixed prime positions at exponents below $`\theta`$. We first show that the restriction $`|R_3|\le N^\eta`$ in (1) has a power saving for some fixed $`\eta>0`$, even **without** restricting prime factors of $`m`$.

Step 4 [uses THM_LIFT_TAIL, Steps 1–2]. The bounds [Reduction (4)–(5)](../../archive/legacy/product-residuals/reduction.md#2-central-envelopes-and-single-rows) give

```math
\int |R_i(t;L)|^2+\int |R_i(t;L)|^3\lesssim L/N.
```

Indeed $`\sum_q c_q\lesssim N,\ q c_q\le Y`$ for counts $`c_q`$ of labels divisible by $`q`$, giving the square with Parseval. Poisson summation at a level $`|R_i|\gtrsim A`$ growing by a power gives $`\gtrsim NA/L`$ hits at radius $`\lesssim1/L`$ after deleting a largest center. A center containing half the contributing labels would have $`q\lesssim hL/A`$ and distance $`\lesssim1/(YL)`$ and hence already be removed. The raw tail gives the cube. Use one common subpower width for all tails, taking sufficiently many fixed derivatives successively. Consequently $`\int\max_d |B_d|^3\lesssim W/N`$ by $`\sum_b1/b\lesssim1`$ over distinct subproducts. For each $`b`$ the sum $`\sum_{d:b\mid d} H_d`$ has square integral $`\lesssim W/(bN)`$ since $`d\mid m`$, $`mv\ne0`$, and each product frequency has subpower multiplicity. Thus $`\int|\mathcal S|\lesssim W/N`$ by first summing in $`b`$ and using Cauchy.

Step 5 [uses THM_ROUGH_TRANSFER Step 6, Step 4]. For $`J_L(t)=\sum_{|m|\asymp_*L}|F_1(mt)|`$, the number of separated $`1/(YL)`$ cells meeting $`J_L\gtrsim T`$ is $`\lesssim h L^2/T^2`$ whenever $`L^2/(NT^2)`$ saves a power. This is [Reduction (6)](../../archive/legacy/product-residuals/reduction.md#3-a-weak-square-bound) without central terms, using the projection square with the mean absorbed. The same estimate holds for subpower enlargements of the multiplier range and mesh. In particular $`\sum_d |H_d|\lesssim J_W`$ by divisors and on sets of measure $`\lesssim W/N`$ its squared integral is $`\lesssim W/N`$ by dyadic summation above one.

Step 6 [uses Steps 3–5]. If the low-level assertion fails take a diagonal with $`|R_3|\lesssim1`$ and integral $`\gtrsim W/N`$. Include all subpower data, fixed derivatives successively and factors depending only on $`k,d_i`$ in the diagonal, in particular the losses in Steps 9–11. One can then assume $`|R_3|\asymp_*1`$ by Step 4. On this band in measure normalized by $`N/W`$ the three quantities $`1,\sum|H_d|,\max|B_d|`$ have bounded integrals up to subpowers at exponents $`1,2,3`$ respectively. Hölder permits discarding subpower tails of the latter two retaining the lower bound. Keep a set $`E`$ with

```math
|E|\asymp_* W/N,\quad \sum_d |H_d|\lesssim1,\quad
\sum_{d:|B_d|\gtrsim1}|H_d|\gtrsim1,\quad |R_3|\asymp_*1.
```

Indeed keep $`|\mathcal S|\gtrsim1`$ and take the cutoff on $`|B_d|`$ sufficiently small.

Step 7 [uses THM_TAGGED_DICHOTOMY Step 11, Step 6]. Put $`X=YW,\ K=hW^2`$. On half of $`E`$ we have for some $`c_0>0`$ the assignment saving

```math
|E'\cap\bigcup_{q,a}\{t:\|t-a/q\|\le U_q/X\}|
  \lesssim N^{-c_0}(K+\sum_q q U_q)/X. \tag{2}
```

Otherwise [Diagonal §§2–3](../../archive/legacy/rational-products/diagonal.md#2-an-event-for-the-combined-sum) gives (7) there for $`|R_3|\gtrsim1`$ on measure $`\gtrsim W/N`$. This uses greedy deletion and the natural-cell count from Step 4 with derivatives, independently of $`D`$. [Ordinary §1](../../archive/legacy/rational-products/ordinary.md#1-a-common-geometry) with multiplier one, applied only to this large residual, yields $`\gtrsim N`$ labels on a translated progression of length $`\lesssim N`$. The scale verification of Tagged Dichotomy Step 11 uses $`W^2/N`$ power-small, polynomial $`Y\ge N`$ and the disjoint cutoff of Step 1. Such a progression is contained in a centered rank-two progression of volume $`\lesssim N`$ by adjoining its translate, violating Step 2.

Step 8 [uses THM_LIFT_TAIL, Steps 4,7]. Apply [Transverse §2](../../archive/legacy/product-residuals/transverse.md#2-simultaneous-upper-bounds-on-the-second-list) to role 2 for all subproducts. For $`c'<c_0/4`$ positive no center at $`bt`$ carries $`\ge N^{1-c'}b/W`$ hits at width $`\lesssim b/W`$ on the retained set, losing negligible mass. Indeed there are $`\lesssim W N^{c'}/b`$ possible denominators $`q\lesssim h W N^{c'}/b`$ by divisor counting, with $`t`$ at distance $`\lesssim1/X`$ from a fraction of denominator $`bq`$. Their total cost in (2) is $`\lesssim K N^{2c'}`$ using $`\sum_b1/b\lesssim1`$. Thus we may use $`\widetilde B_d=\sum_{b\mid d}\mu(b)G_2(bt;W_2/b)`$ in the lower bound in Step 6 by Poisson summation. Also keep all hit counts at full angles $`dt`$ bounded by $`\lesssim ND/W`$. The raw tail above $`MND/W`$ costs $`\lesssim W/(NdM^3)`$ per $`d`$ for each fixed positive exponent of $`M`$. Sum and take a slow diagonal. Allow common enlarged widths covering shifts $`\lesssim D/X`$ there.

Step 9 [uses THM_DENSE_GRAPH_INPUT, THM_BRANCH_TRANSPORT Step 2, Steps 5–8]. On measure $`\gtrsim W/N`$ retain $`\asymp_*\ell`$ products per point, $`1\le\ell\lesssim D`$, with $`|\widetilde B_d|\gtrsim1,\ |H_d|\gtrsim1/\ell`$ by dyadic selection in Step 6. Then $`J_{W/D}(dt)\gtrsim1/\ell`$. Step 5 gives $`\lesssim K\ell^2/D^2`$ output bins at mesh $`D/X`$ since $`W^2\ell^2/(D^2 N)`$ saves a power. For $`M`$ separated input cells meeting this set the projection square including the mean gives

```math
M^2\ell^2\lesssim(K\ell^2/D^2)MD^2(1+MD/X).
```

Thus $`M\lesssim K`$ since $`KD/X=WD/N`$ saves a power. Take $`\gtrsim K`$ spaced representatives in cells with $`\gtrsim1/X`$ measure each. They inherit (2) for $`U_q\ge1`$ by enlarging radii. Apply Dense Graph at $`P'=D,\ N'=XD/K,\ h'=K/D^2`$: $`h'`$ grows by a power, $`D^3/N'=D^2W/N`$ saves a power. Hence $`\ell\lesssim1`$.

Step 10 [uses Steps 8–9]. Some output bin with center $`y`$ receives $`\gtrsim D^2`$ distinct branches $`t=(y+\lambda+j)/d,\ |\lambda|\lesssim D/X,\ j\bmod d`$ by spacing. Follow [Transverse §§4–5](../../archive/legacy/product-residuals/transverse.md#4-tests-on-the-digits). Poisson summation gives

```math
\widetilde B_d(t)=\frac{W_2}N\sum_{v,n} c_{2,v}
\widehat\psi_2((W_2/d)(n-v(y+\lambda)))
\prod_{p\mid d}(1_{n+jv\equiv0\bmod p}-1/p)+O(N^{-90}).
```

Indeed a numerator $`m`$ in the $`b`$-row gives $`n=(d/b)m-jv`$. There are $`\lesssim ND/W`$ points $`(v,n)`$ at $`|vy-n|\lesssim D/W`$ by Step 8. Separate the smooth factor by Fourier series on the two point coordinates $`(W/D)(n-vy),v/Y`$ at subpower total coefficient cost, as in that proof. A real sum $`F`$ of the displayed digit products, one coefficient of modulus at most one per branch, satisfies $`\sum_{v,n}|F(v,n)|\gtrsim (N/W)D^2`$ by choosing phases. Also $`|F|\lesssim D`$ since summing the absolute product over all $`j`$ costs at most $`2^k`$ per $`d`$.

Step 11 [uses THM_TAGGED_DICHOTOMY Steps 1–2, Step 10]. Take $`v_*=1+\beta-\alpha+2u,\ g_*=\beta+\Delta/10,\ t_*=1-\alpha-u,\ e=\Delta/8`$ in those steps. The points fit an origin-centered ellipse of area $`\lesssim YD/W\le N^{v_*}`$. Omit content above $`N^{g_*}`$: dyadic bands spanning dimension two have $`\lesssim N^{v_*-g_*}`$ points in total by area after primitive division with multiplicities. A line contributes $`\lesssim N^{1-c'}D/W`$ by Step 8. Both costs are negligible since $`v_*-g_*<t_*`$. Thus a band retaining the lower bound contains $`\asymp_*ND/W`$ points. The squared average of $`|F|`$ on it is $`\gtrsim D^2`$. Tagged Dichotomy Step 2 and [Transverse (19)](../../archive/legacy/product-residuals/transverse.md#5-moment-contradiction) give upper bound $`\lesssim D^{1-2e}D`$ since the symbols are evaluated at units in the first coordinate. Apply those estimates before the diagonal in Step 6, so constants and all losses for each fixed prime system cost subpowers. This contradiction proves the low-level assertion.

Step 12 [uses THM_SPECTRAL_RENEWAL, Steps 3–4]. Fix the resulting $`\eta>0`$. Above $`|R_3|\ge N^\eta`$, separate each summand after expanding $`B_d`$ according as $`|R_2(bt;W_2/b)|\le |R_3(t)|`$ or larger. In the first case the summed integrand in (1) is majorized up to subpowers by

```math
|R_3(t)|^2(S_{W_3}(t)+S_{W_3}(-t)),
```

where $`S`$ uses $`F_1`$ with cutoff $`N^\theta`$ and a subpower allowance including $`W_1/W_3`$, by divisor multiplicity. On dyadic levels $`|R_3|\asymp A`$ apply Spectral Renewal with $`M=\max(1,W_3/A)`$, replacing $`A`$ by $`\min(A,W_3)`$ to preserve $`AM=W_3`$. Its count premise holds by Step 4 and $`W_3^2,hW_3`$ are power below $`N`$. We get a power saving against $`W/N`$ since $`\sigma A^3=W_3/N`$.

Step 13 [uses THM_SPECTRAL_RENEWAL, Step 12]. In the second case group by $`b`$. At $`y=bt`$ the majorant for this group is

```math
|R_2(y;W_2/b)|^2(S_{W_2/b}(y)+S_{W_2/b}(-y))
```

up to subpowers, restricted to $`|R_2|\ge N^\eta`$. Indeed $`b\mid m`$ so $`m/b`$ has the same prime cutoff and gives the new summation index. Integrate by Haar invariance and apply Step 12 at scale $`W_2/b`$ to gain a power against $`W/(Nb)`$. Uniform $`\theta,c>0`$ follow by diagonal selection if necessary, taking a worst $`b`$ and using the fixed $`\kappa`$ in Step 2. Sum $`\sum_b1/b\lesssim1`$. This proves (1).

Step 14 [uses Steps 2–3]. One may place $`R_3`$ inside the absolute value and require units in roles 2 and 3 only relative to the corresponding $`d`$, by restricting both coefficient lists there to $`(v,d)=1`$. Use the independent color selection of [Reduction §1](../../archive/legacy/product-residuals/reduction.md#1-randomly-selected-lists). Linearity holds because the central rule is deterministic. Step 2's progression exclusions pass to sublists.
