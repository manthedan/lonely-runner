# THM_RAW_COLLAPSE

[THM_RAW_COLLAPSE](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_PROJECTED_ROW]. All scales are polynomial in $`N`$, with uniform $`N^{o(1)}`$ losses written $`\lesssim,\gtrsim,\asymp_*`$. Fix $`\epsilon>0`$,

```math
Y=Nh,\quad h\ge1,\quad N^\epsilon\le M\le N^{1/2-\epsilon},
  \quad A\ge N^\epsilon,\quad W=M A,\quad X=Y W,\quad \sigma=M/(NA^2).
```

Let $`V\subseteq[Y/2,Y]`$ contain at most $`N`$ distinct integers and let $`E`$ be a set of uniform times modulo one of measure $`\gtrsim\sigma`$. At each $`t\in E`$, at least $`\gtrsim N/M`$ hits $`|vt-n|\lesssim1/W`$ survive deletion of all hits at a most populated center $`n/v`$. Take real lifts. Then any one of the following conditions implies the corresponding structural conclusion on a subsequence.

* If $`E`$ is covered by strips $`\|t-a/q\|\le U/X`$ with arbitrary $`a\bmod q`$ and a family of $`(q,U)`$, $`q\ge1`$ integral, $`U\ge1`$, satisfying

```math
\sum q U\lesssim h M^2, \tag{1}
```

then a translated arithmetic progression of length $`\lesssim N`$ contains $`\gtrsim N`$ members of $`V`$.
* Fix another set $`B\subset[1,Y]`$ of at most $`N`$ distinct integers. Suppose at each $`t`$ some integer $`d=d(t)\in[P,2P)`$, $`1\le P\le M`$, gives

```math
\#\{w\in B:\|w d t\|\lesssim P/W\}\gtrsim NP/M. \tag{2}
```

All centers are allowed. Then either the same progression conclusion on $`V`$ holds, or on a set of measure $`\gtrsim \sigma/P`$ at least $`\gtrsim NP/M`$ hits from $`B`$ at width $`\lesssim P/W`$ survive one largest-center deletion. In this second case if $`h\le N^{1-\epsilon}`$ and $`M/P\le N^{6/17-\epsilon}`$, a centered integral progression of rank two and volume $`\lesssim N`$ contains $`\gtrsim N`$ members of $`B`$.
* If $`h\le N^{1-\epsilon}`$ and $`P\asymp_* M`$, the same two progression alternatives hold with **translated** rank two allowed for $`B`$ and with an arbitrary additional shift $`\theta(t)`$ inside the norm in (2).

Step 2 [uses Step 1]. Here a rank-two progression consists of $`a i+b j`$ with $`|i|\le I, |j|\le J`$, integral variables and volume $`(2I+1)(2J+1)`$. Time subsets and choices can all be taken measurable, using finite bands and least witnesses. The same statements apply if one starts with any event of measure $`\gtrsim\sigma`$ satisfying the two required counts even with arbitrary choices of label witnesses on that event.

Step 3 [uses THM_RAW_PROJECTION_INPUT]. Suppose (1) holds. Bound the original hit widths by $`D/W`$ and their remaining count below by $`T=\lfloor N/(M D)\rfloor`$ for one subpower $`D\to\infty`$. Apply Raw Projection at

```math
P_0=A/D^4,\qquad  P_0(2ND/W)=o(T),\qquad
1/(P_0^2 T)\asymp_*\sigma.
```

This gives a set of measure $`\gtrsim M/N`$ of times $`y=p t\bmod1`$ for some prime $`P_0\le p\le 2P_0`$ and $`t\in E`$. At least $`T/2`$ hits survive at radius $`1/L_*=2P_0D/W`$ there, with $`T L_*/N\to\infty`$ and $`L_*\asymp_* M`$. Using the polynomial-label clause gives the direct prime image with no additional translations.

Step 4 [uses Step 3]. At each such $`y`$ a reduced denominator $`q'\mid q`$ works in a strip with radius $`2U/(Y M)`$. Each $`q`$ has subpower many possible $`q'`$ by the divisor bound. Group the resulting family dyadically by $`q'`$ and $`U`$ retaining measure $`\gtrsim M/N`$ for one group. For $`q'\asymp Q,\ U\asymp U_0`$ there are $`\lesssim h M^2/(Q U_0)`$ denominators. If $`U_0`$ grows by a power, dyadically refine actual offsets to a common size $`U_1\lesssim U_0`$ in these units, allowing sizes below one together. Thus the assignments have

```math
Q U_1\lesssim h M^2,\qquad \#\mathcal D\lesssim h M^2/(Q U_1),\qquad U_1\ge1.
```

Step 5 [uses THM_TAGGED_DICHOTOMY Step 11, Steps 3–4]. Apply the hit test of [Power Heights, Projection §§1–4](../../archive/legacy/power-heights/projection.md) with $`L=M`$ and $`K=h M^2`$. For clarity the hit test has a positive Poisson kernel lower bound on this set by $`T L_*/N\to\infty`$. At subpower offsets $`|u|`$ in units $`1/(YM)`$ all hits at multiples of the assigned denominator have one center, so the same bound holds after cutting to $`(v,q')\le D' q'/M`$ for a sufficiently large subpower $`D'`$. A single nonzero smooth band $`|m|\asymp L_0`$ retains the lower bound up to subpowers on measure $`\gtrsim M/N`$, with $`L_0\asymp_* M`$ by the Parseval and divisor calculation in §2 there.

Step 6 [uses Step 5]. The single-band alternatives apply exactly as in [Tagged Dichotomy](THM_TAGGED_DICHOTOMY.md) Step 11 for polynomial height: $`K/Y=M^2/N`$ saves a power, and for remaining length of positive exponent choose the fixed moment $`j`$ first, then dual tolerance $`\rho`$ with $`4j\rho<1-2[M]`$, using limiting exponents in base $`N`$. The alternatives are the large frequency with $`(m,q')\asymp_* M`$, or the principal divisor of size $`\asymp_* q'/M`$ at subpower offsets. In both, §4 of the cited projection proof gives a translated progression of length $`\lesssim N`$ with $`\gtrsim N`$ labels. Neither reduction requires disjointness of the strips. This proves the first assertion.

Step 7 [uses Step 1]. In (2) pigeonhole a common band $`B'\subset[Y'/2,Y']`$ of the comparison labels, retaining the measure and threshold up to subpowers. One may take $`Y'\le 2Y`$. A center $`a/q`$ in reduced form supporting $`\gtrsim NP/M`$ hits in this band at $`dt`$ satisfies

```math
q\lesssim Y'M/(NP),\qquad \|dt-a/q\|\lesssim P/(W Y').
```

Only $`\lesssim M/P`$ such $`q`$ are available, since each divides $`\gtrsim NP/M`$ members of $`B'`$ and each member has subpower many divisors. Thus these times $`t`$ are covered by strips with denominators $`dq`$ and a common $`U\lesssim Y/Y'`$ (enlarged to at least one). Their total cost satisfies (1):

```math
\sum_{d,q}d q U\lesssim P(M/P)\cdot (Y'M/N)\cdot Y/Y'=hM^2.
```

This counts all possible labels, digits and moving choices of $`d`$.

Step 8 [uses Steps 6–7]. If such center concentration holds on measure $`\gtrsim\sigma`$ the first alternative follows. Otherwise we retain the same order of measure with $`\gtrsim NP/M`$ surviving hits of $`B'`$ after one deletion. Some one $`d`$ works on measure $`\gtrsim\sigma/P`$. Taking the image under multiplication by this $`d`$ preserves at least that measure, by Haar invariance. Reduction of lifts translates all centers by the same integer. Enlarging the list back to $`B`$ cannot lower its count after a largest deletion.

Step 9 [uses THM_LOW_HITS_INPUT, Step 8]. For the progression conclusion assume the two extra scale bounds. Here $`T'=NP/M`$ beats the mean scale $`NP/W`$ by $`A`$. The raw bound THM_LIFT_TAIL on the band forces $`|B'|\gtrsim N`$, since the measure is $`\gtrsim M/(P N A^2)`$. Thus $`N'=\min(N,\lfloor Y'\rfloor)\asymp_*N`$ and $`|B'|\le N'`$. Use Low Hits with size $`N'`$, height $`Y'/N'`$, multiplier width parameter $`W/P`$, amplitude $`A`$, and quotient $`M/P`$. Both exponent inequalities hold with $`\epsilon`$ reduced by a fixed factor. The centered progression on $`B'`$ follows.

Step 10 [uses Steps 7–9]. If (2) uses a common shift $`\theta(t)`$ and $`P\asymp_*M`$, there are $`\gtrsim N`$ successful labels at each time. By averaging their indicators fix one $`w_0\in B`$ successful on measure $`\gtrsim\sigma`$. The distinct positive differences $`|w-w_0|`$ for $`w\ne w_0`$ form a list in $`[1,Y]`$ of size $`\le N`$ with multiplicity at most two before deduplication. On the selected set they satisfy (2) without the shift. Translating the resulting centered progression by $`w_0`$ works because the progression is symmetric and at least one sign gives $`\gtrsim N`$ original labels.

Step 11 [uses Step 10]. In particular at $`P\asymp_*M`$ the structural alternatives hold if on $`E`$ for some such $`d`$, some real $`\theta`$ and some consecutive interval $`J`$ of $`\lesssim A`$ integers one has

```math
\frac1N\sum_{w\in B}
  \left|\sum_{j\in J} e^{2\pi i j(wdt-\theta)}\right|
\gtrsim A.
```

Indeed the geometric sum is bounded by $`\min(|J|,1/\|wdt-\theta\|)`$, so $`\gtrsim N`$ terms require distance $`\lesssim1/A`$. The interval, shift and dilation may all vary with the row. Thus any bounded weights on the individual labels and a common linear phase on the multiplier interval have the same obstruction.
