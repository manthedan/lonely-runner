# THM_MARKED_FLOW

[THM_MARKED_FLOW](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_MARKED_FLOW]. Fix $`\epsilon>0`$ and use uniform subpower losses in $`\lesssim,\gtrsim,\asymp_*`$. For $`N\to\infty`$ let $`V,B`$ be two arbitrary lists, each of at most $`N`$ distinct positive integer labels of polynomial size. For polynomial parameters use

```math
T=NA/W,\quad \sigma=(T A^2)^{-1},\quad
W'=W/P,\quad \mu=N/W',
  \qquad P\ge1,\quad N^\epsilon\le A\le W,\quad T\ge N^\epsilon.
```

Take any measurable set $`E`$ of times modulo one, each with $`\gtrsim T`$ hits $`|vt-n|\lesssim1/W`$ from $`V`$ at **distinct** centers $`n/v`$ in a real lift. Let $`X_B(y)`$ count all hits from $`B`$ at width $`U/W'`$ with any fixed $`1\le U\lesssim1`$. For a polynomial $`A'\ge N^\epsilon`$ put

```math
T'=\mu A',\qquad L=A/A',\qquad
\sigma'=1/(T'A'^2)=\sigma L^3/P.
```

Step 2 [uses Step 1]. Allow arbitrary measurable marks on the pairs $`(t,d)`$ with $`t\in E`$ and integer $`P\le d<2P`$, requiring only $`X_B(dt)\gtrsim T'`$ on the marked set. Then

```math
I=\int_E\sum_{P\le d<2P}1_{\mathrm{marked}}(t,d)\,dt\lesssim\sigma L. \tag{1}
```

If $`I\gtrsim\sigma L`$ then $`L\lesssim P`$, $`T'\lesssim N`$, and on measure $`\gtrsim\sigma'`$ the original list $`V`$ has $`\gtrsim T'`$ hits at width $`\lesssim1/W'`$ surviving deletion of all hits at one most populated center. Each such time $`y`$ is $`dt`$ modulo one for $`\gtrsim(P/L)^2`$ distinct marked pairs. In particular, for $`0<[L]<[P]`$ this gives saturation at a strictly smaller quotient $`W'/A'=N/T'`$ than $`W/A`$, using limiting exponents in base $`N`$.

Step 3 [uses Step 2]. In particular one may test by the sum of all large amplitudes:

```math
\int_E \sum_{P\le d<2P} \frac{X_B(dt)}{\mu}
1_{X_B(dt)\ge N^\epsilon\mu}\,dt\lesssim \sigma A.
```

At the lower order some band gives the conclusion of Step 2. This follows by dyadic summation with $`A'`$ the lower endpoint of the amplitude band. The comparison list need have neither the height nor the arithmetic of $`V`$.

Step 4 [uses THM_LIFT_TAIL, Step 1]. If the marked set is nonempty on a subsequence then $`W'\gtrsim A'`$, since $`X_B\le N(1+2U/W')`$. Thus $`T'\lesssim N`$ and we may assume all radii below are $`o(1)`$. If $`L\gg P`$ by a power, (1) holds strictly from $`|E|\lesssim\sigma`$ by the raw tail. Hence take $`L\lesssim P`$, so $`T'=TP/L\gtrsim T`$.

Step 5 [uses Step 1]. At $`y`$ write $`(t,d)`$ for a marked preimage, so $`t=(y+j)/d`$ with $`0\le j<d`$, using $`y\in[0,1)`$. Each original hit becomes $`(v,d n-jv)`$ at $`y`$. These projected hits have width $`U_*/W'`$ for a common $`U_*\lesssim1`$, $`U_*\ge1`$, and distinct centers by injectivity of the affine map. Let $`S_b(y)`$ be the surviving count on the list

```math
V_b=\{v/b:v\in V,\ b\mid v\}
```

at width $`U_* /(b W')`$. Here $`b\le 2P`$ is a positive integer. Dividing both coordinates by $`b`$ leaves the center unchanged, hence $`S_b\le S_1`$.

Step 6 [uses Step 5]. For each preimage keep a common $`b=(d,v)`$ on $`\gtrsim T`$ of the projected hits, losing at most a divisor count. This $`b`$ divides $`d n-jv`$ also. Choose just one of the resulting hits per center, remove one largest center from the entire $`V_b`$ count and form ordered pairs of those retained. There are $`\gtrsim T^2`$ pairs by distinctness. A specified pair in $`V_b`$ determines $`\lesssim1`$ possible $`d`$, since $`d`$ divides the nonzero determinant of the two projected hits after multiplying both coordinates back by $`b`$. The first such hit fixes $`j`$ modulo $`d/b`$ by $`(v,d)=b`$. Thus with $`T_0\asymp_* T`$ a uniform lower cutoff on the retained count, the number $`R_b(y)`$ of preimages using this $`b`$ satisfies

```math
R_b\lesssim b T^{-2} S_b^2 1_{S_b\ge T_0}. \tag{2}
```

The factor $`b`$ can be large. With $`R=\sum_b R_b`$, the change of variables gives $`\int R\asymp P I`$.

Step 7 [uses THM_LIFT_TAIL, Step 6]. Write $`N_b=|V_b|`$, $`\mu_b=N_b/(b W')=\mu (N_b/N)/b`$. For any set $`Z`$ of measure $`m`$,

```math
\int_Z S_b^2 1_{S_b\ge T_0}\lesssim
m\mu_b^2+m^{1/3}\mu_b^{4/3}.
```

Indeed use the raw tail above $`\mu_b`$ times any fixed small power, with $`T_0`$ ensuring a positive power lower bound, and integrate the minimum of $`m`$ and the cubic bound. Let the small power decrease to zero. Since $`\sum_b N_b\lesssim N`$ by divisors, for any $`D\ge1`$ this proves

```math
T^2\int_Z \sum_{b\ge D} R_b
  \lesssim D^{-1}m\mu^2+D^{-1/3}m^{1/3}\mu^{4/3}. \tag{3}
```

Step 8 [uses Step 5]. Put $`\mathcal Y=\{y:X_B(y)\gtrsim T'\}`$ with the actual uniform mark threshold. Say $`y`$ is central if some one center carries at least half that threshold from $`B`$. On the central set $`\mathcal C`$, one has

```math
\int_{\mathcal C} S_b \lesssim \mu_b\,\mu/T'^2. \tag{4}
```

Indeed choose a dyadic comparison height $`H/2<w\le H`$ supplying $`\gtrsim T'`$ hits at this center $`a/q`$ in reduced form. There are $`\lesssim N/T'`$ possible $`q`$ at this height by divisors, each $`\lesssim H/T'`$ by counting multiples. The center is within $`\lesssim 1/(HW')`$ of $`y`$.

Step 9 [uses Step 8]. For the upper bound on $`S_b`$, remove the center $`a/q`$ instead of a largest one. For each label $`v/b`$ integrate all remaining hits over the arcs of this $`q`$, summing over numerators. This costs $`\lesssim q/(H b W'^2)`$ by the distinct-center pair bound: use labels $`q,v/b`$ at radii $`\lesssim q/(H W')`$ and $`\lesssim1/(b W')`$. For these two labels the signed nonzero displacement divided by their gcd indexes a decreasing sequence of intersection lengths on each half-line. Multiplying by the gcd for the simultaneous translates, the sum is bounded by the corresponding integral, four times the product of the radii, as in [Raw Center Tail §2](../../archive/legacy/raw-center-tail/tail.md#2-the-variance-and-an-arithmetic-bound). Summing the stated denominators, labels and heights proves (4).

Step 10 [uses THM_LIFT_TAIL, Steps 6–9]. Set $`Z=\{S_1\ge T'/D_0\}`$ for a subpower $`D_0\ge1`$. Its measure is $`\lesssim\mu^2/T'^3=\sigma'`$, so (3) gives $`T^2\int_Z R\lesssim\mu^2/T'`$. On $`\mathcal C\setminus Z`$ use $`S_b\le T'/D_0`$ and (4), giving the same bound. On $`\mathcal Y\setminus\mathcal C`$ the measure is $`\lesssim\sigma'`$ by the raw tail for $`B`$. Thus (3) again gives that bound. This proves (1) since $`\mu^2/(P T^2 T')=\sigma L`$.

Step 11 [uses Steps 7–10]. If $`I\gtrsim\sigma L`$, the contribution with $`S_1<T'N^{-\eta}`$ saves a fixed power for each sufficiently small fixed $`\eta>0`$. On $`\mathcal C`$ use the factor $`N^{-\eta}`$ in place of $`1/D_0`$ above. Elsewhere use (3) with $`D=N^{\eta/2}`$; for $`b<D`$ use (2), $`\sum_{b<D}b\le D^2`$ and $`S_b\le S_1`$ for a strict saving. Thus one can retain the same order of the integral on $`\{S_1\gtrsim T'\}`$ by a slow diagonal. This set has measure $`\lesssim\sigma'`$. Since $`P\sigma L=\sigma'(P/L)^2`$, we may there require $`R\gtrsim(P/L)^2`$ as well. By (3) with $`D=1`$, a set carrying that order of integral cannot have measure power-smaller than $`\sigma'`$. This proves the full assertion.

Step 12 [uses THM_LOW_HITS_INPUT, Step 2]. If $`V\subset [Y/2,Y]`$, $`Y=Nh`$ with $`1\le h\le N^{1-\epsilon}`$ and $`W'/A'\le N^{6/17-\epsilon}`$, saturation gives $`\gtrsim N`$ labels of $`V`$ in a centered rank-two progression of volume $`\lesssim N`$. Indeed use Low Hits at $`W'`$ with $`A'`$ capped to $`W'`$ if necessary at subpower cost. In particular at $`P=M=W/A`$, $`A\le N^{6/17-2\epsilon}`$, the high-amplitude expression in Step 3 saves a fixed power unless this progression exists on a subsequence: $`W'/A'=A/A'`$ is then in range on every high band.
