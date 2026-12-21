# THM_RAY_APERTURE

[THM_RAY_APERTURE](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_RAY_APERTURE, OBJ_RAY_PRICES].** For positive integers $`G=G_N`$ put

```math
D_G(C)=\{v\in\mathbb N:v/G=k/b,\ (k,b)=1,\ k\le CN,\ b\le C\}.
```

Suppose $`|V_N|\le N`$, $`p_N(V_N)\to0`$ and $`\lim_{C\to\infty}\limsup_N |V_N\setminus D_G(C)|/N=0`$. For **every** $`T_N\to\infty`$ retain $`V_N\cap D_G(T_N)`$. Every time without a strict hit on the retained list has fractional coverage at least one by the actual events $`E_{Q,m}`$ of [Ray Prices](THM_RAY_PRICES.md), with $`Qm\le G N T_N`$ and total cost $`o(1)`$. Both $`G`$ and its prime exponents may vary arbitrarily. No rounding to whole speeds is asserted.
2. **Step 2 [uses 1, THM_RAY_PRICES].** Suppose cost $`\ge\epsilon>0`$ along a subsequence. Use Ray Prices Step 2, reserving the endpoint strips **multiplied by $`G`$**. Obtain a probability on remaining missed times $`t`$ with

```math
\lambda_N(E_{Q,m})\le K\varphi(Q)/(NQm),\qquad K=2/\epsilon.
```

Use the compact frames $`B`$ of [Moment Repair, input §1](../../archive/legacy/moment-repair/input.md#1-controlling-individual-labels) at $`\Theta=G t`$. For integral basis columns $`c`$ we have $`(x_c,y_c)=Bc=(q/N,N(q\Theta-j))`$. Record both integral rows $`(\alpha,\gamma)`$ giving $`q,-j`$ as a profinite determinant-one frame. Along a further subsequence stabilize $`b\mid G`$ for each fixed positive $`b`$. Denote the resulting admissible denominators by $`\mathcal B`$, closed under taking divisors and least common multiples.
3. **Step 3 [uses 2, INPUT_RAY_MARKS].** Color $`k>0`$ by the bits $`V_b(k)`$ testing $`(k,b)=1`$ and $`G k/b`$ in the retained list before additions, for $`b\in\mathcal B`$. At a primitive $`c`$ with $`x_c>0`$ an index $`(a,b)`$, $`a\in\mathbb N`$, $`b\in\mathcal B`$, $`(a,b)=1`$, is active when

```math
b\mid W_c,\qquad |y_c|<b/a,\qquad W_c=\gamma c.
```

Its selection tests $`V_b(aq)`$. Indeed a hit of $`Gk/b`$ at integer $`i`$ factors $`(k,-bi)=a(q,-j)`$ with $`a\perp b`$, $`b\mid j`$ and $`(q,j)=1`$, and conversely.
4. **Step 4 [uses 3].** Take the input laws of [Moment Repair §§2–3](../../archive/legacy/moment-repair/input.md#2-the-marking-input) with $`U_c=(x_c,J_c,Z_c)=(x_c,\alpha c,R_c z)`$, $`d\sigma=dx\,dJ\,d\nu`$. Use [horizontal transport §1](../../archive/legacy/shifted-diagonal/transport.md#1-reading-a-horizontal-index) on the countable family $`\prod_{(a,b)\in A}(1-V_b(aq))`$ for finite $`A`$. This is the same simultaneous splitting of bounded horizontal tests there, with all principal levels. Thus empirical horizontal void tests converge locally as in input (3) to $`H_A\,d\sigma`$. Ordinary conditional void probabilities are $`H_A(U_c)`$, independent across primitive lines given the joint data. Write $`F_b=1-H_{\{(1,b)\}}`$. Then $`1-H_{\{(a,b)\}}(U)=F_b(ax,aJ,T_a Z)`$, $`T_a`$ preserves $`\nu`$, $`F_b`$ vanishes unless $`(J,b)=1`$, and $`\sum_b\int F_b\,d\sigma\le1`$ by disjoint reduced denominators. Use consistent versions of the conditional laws as in input (4). Under ordinary sampling take $`t`$ uniform modulo $`N!`$, giving $`\Theta`$ uniform modulo $`N!`$. Almost surely some active index is selected in the ordinary limit. Indeed first trim to bounded $`b,k/N`$ using tightness and the $`2/N`$ hit cost. For fixed such bounds the lattice vectors $`(k/N,N(k\Theta-bi))`$ lie in a bounded box. Pass to the marked limit by local charts and Haar-null boundaries as in input §2, then exhaust the bounds.
5. **Step 5 [uses 2–4].** Let $`\Pi(dJ,dW)`$ be normalized Haar on profinite primitive pairs. Its first marginal is $`\zeta(2)\Psi(J)\,dJ`$, $`\Psi(J)=\prod_{p\mid J}(1-1/p)`$, and $`W`$ is conditionally Haar except for the unit conditions at $`p\mid J`$. Fix $`M\in\mathcal B`$, $`e\mid M`$, $`0<R\le e`$. In the singular input law extracted from $`\lambda_N`$ one has

```math
\mathbb E \sum_{\substack{c\ {\mathrm{primitive}},\ x_c>0,\ |y_c|<R\$W_c,M)=e}}\delta_{U_c}
\ \le\ 2 K R\, H_A\,dx\,d\nu\,\Pi(dJ,(W,M)=e). \tag{1}
```

Here $`A`$ is any finite set of indices with $`b\mid e`$ and $`R\le b/a`$, including the empty set.
6. **Step 6 [uses 5].** For fixed $`q=O(N)`$ there is at most one relevant $`j`$. Put $`D=(j,G)`$, so $`D\perp q`$ and $`(D,M)=e`$. The event with this $`D`$ is contained in $`E_{Q,m}`$ for $`Q=Gq/D`$ and $`m=\lfloor D/R\rfloor\ge1`$, since $`j/D`$ is primitive modulo $`Q`$. Eventually $`Qm\le GNT_N`$. Its bound is $`2 K R\,\varphi(Gq/D)/(N Gq)`$. Summing over eligible $`D\mid G`$ gives

```math
\frac{2 K R}N\frac{\varphi(q)}q\Pr\{(W,M)=e\mid J=q\}
```

by counting all $`j`$ modulo $`Gq`$ coprime to $`q`$, with the displayed conditional law defined prime by prime. All required bits at $`q`$ vanish. Majorize $`\varphi(q)/q`$ by its product through a fixed prime cutoff, use the empirical relation of Step 4 and the open vertical condition, then increase the cutoff as in Ray Prices Step 3. This gives (1), even saving the normalization $`\zeta(2)`$. The same bound with $`A=\varnothing`$ holds at $`x_c<0`$ by negation, which preserves both reference factors. There is almost surely no primitive $`c`$ with $`x_c=0,\ |y_c|<(W_c,M)`$ by the same finite estimate for $`|q|\le hN`$, of cost $`O_M(h)`$ as $`h\downarrow0`$; $`q=0`$ is impossible here for large $`N`$.
7. **Step 7 [uses 5–6].** The old conditional probability $`Z_*`$ of no selections on all old active indices is almost surely positive. First, on $`0<x_c<X`$, $`|y_c|<Y`$, the chance of any primitive line with active-set void probability zero is zero. To see this, truncate the index list to a finite one and let $`M`$ be the least common multiple of its denominators. For each $`e\mid M`$ order indices with $`b\mid e`$ by decreasing $`b/a`$. The active set is a prefix. For $`0<\xi<1`$ partition $`U`$ by the **first** prefix $`A`$ with $`H_A(U)<\xi`$, when one exists. If the truncated active-set probability is below $`\xi`$, the indicated prefix is active. Use (1) on that part with $`R=\min(Y,b/a)`$ for the last index. For each $`e`$ the parts are disjoint in $`U`$, so summing over prefixes and $`e`$ costs at most $`2KXY\xi`$. Exhaust the lists then let $`\xi`$ decrease to zero.
8. **Step 8 [uses 7].** For one active index take $`M=e=b`$, $`R=b/a`$, $`A=\varnothing`$ in (1). Its marginal bound is $`O(K\Psi(J)/a)\,d\sigma`$, since

```math
\Pi(dJ,b\mid W)=\zeta(2)\Psi(J)1_{(J,b)=1}\,dJ/b.
```

The sum of expected selection probabilities is finite. Indeed put $`t_0=ax,\ I=aJ`$ and use

```math
\sum_{a\mid I}\Psi(I/a)/a=1\quad\text{a.e.} \tag{2}
```

as in Ray Prices Step 6. The sum is bounded by a constant times $`\sum_b\int F_b\,d\sigma`$. Thus the sum of factor deficits for $`Z_*`$ is finite, giving positivity by Step 7.
9. **Step 9 [uses 4, INPUT_RAY_CHANGE].** At stage $`P\to\infty`$ take $`\eta=1/(100P)`$, $`0<\tau\le\eta^2`$. Use independent uniforms

```math
x'=\lambda x+\beta y,\quad y'=y/\lambda+u x',\qquad
1-2\eta\le\lambda\le1-\eta,\quad |\beta|\le\eta,\quad |u|\le\tau.
```

Independently use [Moment Repair, perturbation §2](../../archive/legacy/moment-repair/perturb.md#2-polynomial-coefficients), with the following size mixture. In each Lie direction of degree $`j`$ take all coefficients in $`x,y`$ independent uniform on $`[-h,h]`$ given $`h`$, with $`\log h`$ uniform on $`[\log h_0-A,\log h_0]`$ independently for each direction. Take $`A`$ sufficiently large in terms of the finite stage, $`h_0`$ sufficiently small for movement $`\le1/P`$ as there. This gives bounded conditional density $`C_P`$ and convergence on fixed projections. It also gives a **common comparison on every dyadic shell** $`r\le\max(|x_c|,|y_c|)<2r`$, for primitive $`c`$. Indeed normalized by $`h r^j`$, the value has symmetric density $`\le1/2`$ by one pure monomial and support $`[-C_P,C_P]`$. After mixing, the value divided by $`r^j`$ has density bounded by

```math
1_{|s|\le C_P h_0}\frac1{2A}\min(1/|s|,e^A/h_0).
```

Its integral is $`\le1+(1+\log C_P)/A`$. Here the support constant precedes the choice of $`A`$. The product of these majorants has mass $`\le2`$. Exponentiate and complete higher stages as there, obtaining a kernel depending only on $`r,Z_c`$ and preserving $`\nu`$ up to this absolute factor.
10. **Step 10 [uses 5,9].** Choose $`L\in\mathcal B`$ containing every admissible divisor of $`P!`$, and put $`M=\operatorname{lcm}(P!,L)`$. Given the original data, sample a uniform profinite frame $`(\alpha^0,\gamma^0)`$ agreeing with the original modulo $`M`$, independently of Step 9. Put

```math
\alpha'=v\alpha^0+h\gamma^0,\qquad \gamma'=v^{-1}\gamma^0
```

for independent Haar $`v`$ on the units congruent to one modulo $`P!`$ and $`h`$ on $`P!\widehat{\mathbb Z}`$. The three changes together give a law absolutely continuous relative to the ordinary data and converging in probability to the originals on fixed projections as $`P\to\infty`$. For primitive $`c`$ and $`b\in\mathcal B`$, set

```math
E_c=(W_c,L),\qquad d=(b,L)=(b,M).
```

The conditional kernel for the new $`J'_c`$ together with the event $`b\mid W'_c`$ depends only on $`J_c,E_c`$ and maps their reference law to $`\Pi(dJ',b\mid W')`$. Moreover its density relative to $`dJ'`$ is bounded by

```math
C_P\,1_{d\mid E_c}1_{(E_c b,J')=1}
  \frac d b\,\frac{E_c}{\varphi(E_c)}\,\Psi_{\neg L}(J'). \tag{3}
```

11. **Step 11 [uses 10].** Indeed the frame completion at $`c`$ gives a uniform primitive pair over the prescribed residues by completing $`c`$ to an integral basis. At $`p\le P`$, given the second coordinate, $`J'`$ is uniform over its old coset modulo $`P!`$, by $`h`$ if the second coordinate is a unit, by $`v`$ otherwise. At $`p>P`$ dividing $`M`$, $`J'`$ is Haar if the second coordinate is a unit and unit-uniform otherwise. Its nonunit partner costs a density factor $`p/(p-1)`$ exactly when $`p\mid E_c`$. At these prescribed primes the extra digits for $`b`$ have uniform independent cost after $`d\mid E_c`$. At $`p\nmid M`$ use the primitive law in Step 8. Absorbing the finitely many low prime factors and $`\zeta(2)`$ proves (3), with $`C_P`$ independent of $`L,\tau,b`$. The reference law assertion follows also by Haar invariance of both operations.
12. **Step 12 [uses 6,9–11].** On old columns with $`|y_c|<E_c`$, for every $`R>0`$,

```math
\mathbb E\sum_{\substack{c\ {\mathrm{primitive}},\ |y_c|<E_c\\ x'_c>0,\ |y'_c|<R,\ b\mid W'_c}}\delta_{U'_c}
  \ll K R\,dx'\,d\nu\,\Pi(dJ',b\mid W'). \tag{4}
```

To bound density at $`x'=z_0`$, put $`Y=R+\tau |z_0|`$. The vertical test requires $`|y|<Y`$ and has conditional probability $`\ll R/Y`$. On the dyadic shell of Step 9 the horizontal density is $`\ll1/(\eta r)`$ and requires $`|x-z_0|\ll\eta r`$. Use (1) on both signs with $`M=L,\ A=\varnothing`$, vertical threshold $`\min(e,2r,Y)`$. Integrate over the indicated $`x`$ interval, use the common coefficient comparison, and sum over $`e`$ with the reference kernel of Step 10. The resulting bound per shell before the vertical probability costs $`O(K\min(2r,Y))`$ times the displayed reference factors. Shells $`r>Y`$ force $`r\asymp |z_0|`$, so summation proves (4). The same proof with no final vertical test and initial $`|y_c|<\min(R,E_c)`$ uses $`Y=R`$ and no final probability factor.
13. **Step 13 [uses 8,12].** For changed active indices from these columns, expected selections obey the Step 8 summable bound term by term, uniformly in all stages, using $`R=b/a`$ in (4). Thus one can restrict them to any sufficiently large finite list of pairs and $`0<ax'_c<B`$ with arbitrarily small expected loss. This follows by summability before the sum over $`a`$ in (2).
14. **Step 14 [uses 9–11, LEM_RAY_EMERGENCE].** For changed active indices from $`|y_c|\ge E_c`$, bound instead the measure of

```math
(t_0,I,Z)=(a x'_c,a J'_c,T_a Z'_c),\qquad t_0>0,
```

summed over $`a,c`$ at fixed $`b`$, conditional on the original data. On a dyadic shell $`r\le\max(|x_{ac}|,|y_{ac}|)<2r`$ for the **unreduced** column, put $`Y=b+\tau t_0`$. As in Step 12 the real density including the vertical event is $`\ll_P b/(rY)`$ with $`|y_{ac}|\le\min(2r,Y)`$. The changed coefficient law is bounded by $`C_P\nu`$ since $`T_a`$ preserves $`\nu`$. In (3) the substitution $`I=aJ'`$ costs $`a1_{a\mid I}`$ in Haar density. We have $`(I,b)=1`$ since $`(a,b)=1`$. Apply [Emergence](LEM_RAY_EMERGENCE.md) (2) with vertical bound $`\min(2r,Y)`$ to get the density relative to $`dt_0\,dI\,d\nu`$ at most

```math
C_P\min(1,2r/Y)\,(1+r^{-1/10}Z(I)).
```

Again $`r>Y`$ forces $`r\asymp t_0`$ and always $`r\gg t_0`$. Thus the sum is bounded by

```math
C_P(1+(b+t_0)^{-1/10} Z(I)), \tag{5}
```

uniformly in $`L,\tau`$. Here $`Z(I)`$ denotes the divisor series of Emergence.
15. **Step 15 [uses 14].** The bound (5) times $`F_b`$ is integrable after summing over $`b`$ for each $`P`$. Indeed by Young's inequality with power $`40`$ the product of $`F_b`$ and the second term without $`C_P`$ is $`\ll F_b+(b+t_0)^{-4} Z(I)^{40}`$. Choose $`B_P`$ so the resulting sum outside $`b,t_0\le B_P`$ is at most $`1/P`$. Choose $`L`$ also divisible by all admissible $`b\le B_P`$. Take $`\tau B_P<\eta/2`$. In this box the changed event forces $`b\mid E_c`$ and

```math
|a y_c|\le (1-\eta)(b+\tau B_P)<b.
```

Hence no column of Step 14 can enter. This proves an expected loss at most $`1/P`$.
16. **Step 16 [uses 7–15].** Sample selections conditional on the changed data alone. By absolute continuity almost surely some changed active index is selected. With arbitrarily small expected loss Step 13 reduces its search to a fixed finite list and bounded $`ax'_c`$ after Step 15. These columns belong to a deterministic finite set by compactness. Eventually all their denominators divide $`L`$, and a changed active index in the restriction satisfies $`b\mid W_c`$ and $`|a y_c|<b`$ by the contraction in Step 15. With probability tending to one it was old active, since a sign change on any fixed column requires $`x_c\to0`$ and the event $`x_c=0,\ |y_c|<b,\ b\mid W_c`$ is null by (1) and Step 6.
17. **Step 17 [uses 16].** On these finitely many columns ask absence of **all old active indices in the fixed list** at the changed data. The expected product of the corresponding finite $`H_A`$ converges to its old expectation, at least $`\mathbb E Z_*>0`$. Indeed approximate each nonempty factor by continuous functions in $`L^1(d\sigma)`$ on a fixed bounded positive horizontal interval (including the limit at zero in the approximation space). Old arguments have bounded density there by (1) using any index in $`A`$. For changed arguments on the same old event use the last bound in Step 12 with that index, as $`b\mid W_c`$ gives $`|y_c|<b/a\le E_c`$. Ignore sign changes of vanishing probability. Continuous tests converge by Steps 9–10. Conditional independence across primitive lines now contradicts Steps 15–16 by making the expected discarded count less than $`\mathbb E Z_*/2`$.
18. **Step 18 [uses 1–17, THM_ADELIC_FRONTIER, INPUT_GRID_BESSEL].** Consequently if $`|V_N|\le N,\ p_N(V_N)\to0,\ \limsup k_{\mathrm{eff}}(V_N)/N\le.752`$ with arbitrary heights, for every $`T_N\to\infty`$ some sublist on $`g_N[NT_N]`$ admits the same fractional repair **after division by $`g_N`$**, with $`Qm\le NT_N`$. Indeed from any subsequence extract a chart of zero miss by [Adelic Frontier](THM_ADELIC_FRONTIER.md), Step 2 up to the first zero-miss chart, before using minimality. Its tight list $`U_N`$ satisfies Step 1 at the step $`G`$. Choose integer $`C_N\to\infty`$ with $`C_N C_N!\le T_N`$. Keep $`U_N\cap D_G(C_N)`$, which still almost covers. Put $`G'=(G,C_N!)`$ and $`g_N=G/G'`$. Every retained denominator divides $`G'`$. Dividing speeds by $`g_N`$ leaves the same reduced ratios at $`G'`$, preserves the miss measure and gives a list inside $`D_{G'}(C_N)`$. Apply Step 1 to that normalized list at cutoff $`C_N`$, using $`G'NC_N\le NT_N`$. Thus the infimum repair cost over choices of sublist and step tends to zero along the original sequence.
