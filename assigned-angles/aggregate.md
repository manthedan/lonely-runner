# Large sums over individually small prime terms

## 1. Statement

Take the hypotheses of [Theorem 2](assignment.md#1-data) and suppose in addition

```math
h M^4\le N^2 H^{-\epsilon}. \tag{1}
```

Take $`\gamma>0`$ sufficiently small as in that theorem, decreasing its allowed upper bound below $`\epsilon/100`$. For position 1 define

```math
S(t)=\sum_{P\le p\le2P}
1_{\{|D_{1,p}(t)|<H^{-\zeta}\}}\,\alpha_p D_{1,p}(t)
```

with any fixed $`0<\zeta<\gamma/8`$.

**Theorem 4.** There is $`\delta>0`$ such that

```math
|\{t:\ |S(t)|,\ |G_2(t)|\ge H^{-\delta}\}|
  \ll H^{-\delta} M/N. \tag{2}
```

In particular (1) holds with $`M=h=H`$ when $`N=H^{\nu+o(1)}`$ for any fixed $`\nu>5/2`$ and $`\epsilon`$ sufficiently small.

Suppose the conclusion fails. By diagonalization both sums have magnitude $`\gtrsim1`$ on a set of measure $`\gtrsim M/N`$. We may require at most $`P^{1/2}`$ terms with $`|D_{1,p}(t)|\ge H^{-\zeta}`$ at every retained point, since

```math
\sum_p\int |D_{1,p}|^2\lesssim M/N
```

by [the shorter sum bound](individual.md#2-shorter-sums). The discarded measure is $`\lesssim H^{2\zeta}P^{-1/2}M/N`$.

## 2. Representatives

Partition the circle into intervals of length comparable to $`1/X`$. The sum of squared suprema of $`G_2`$ over these cells is $`\lesssim K`$. Use (3) of [Individual](individual.md#2-shorter-sums) at length $`M`$ without the $`\alpha`$ parameter. Thus only $`\lesssim K`$ cells meet the retained set, and we may choose $`\asymp_* K`$ cells containing a measure $`\gtrsim1/X`$ each. After thinning by a constant factor take a retained representative $`t`$ in each chosen cell, with representatives at mutual distances $`\gg1/X`$.

Write $`R=Q U`$ in (2) of [Assignment](assignment.md#1-data). We cannot assign reduced fractions in such a band to $`\gtrsim K`$ representatives using $`\lesssim K/R`$ distinct denominators, even on a subsequence. Indeed assign the same fraction to the retained portion in each cell. The change of offset is bounded, permitted by the band condition. For any such representation of $`t'`$ in that portion, $`S(t')`$ can lose the primes dividing $`q`$ at cost $`O(H^{-\zeta})`$, since the prime window starts at a fixed positive power. The resulting test is the weighted sum of Assignment with at most $`P^{1/2}`$ deletions. The ordinary sum $`G_2(t')`$ supplies the other test. Theorem 2 contradicts this assignment.

## 3. A count of common denominators

We use [the weighted count of common denominators](../square-root-grid/occupancy.md#1-statement-and-reduction) with two changes. In its notation the new scales satisfy

```math
K^3/X^2=h M^4/N^2\le H^{-\epsilon}.
```

Also we assume the assignment exclusion in §2 only up to $`\lesssim K/R`$ denominators, in place of $`\lesssim K^2/R^2`$. We give the details of the changes.

For sufficiently small fixed $`\eta>0`$, in any actual dyadic band with $`R\le K H^\eta`$ at most $`\lfloor H^\eta K/R\rfloor`$ denominators cover at most $`K H^{-\eta}`$ representatives. Here actual offsets use $`|u|\asymp U`$ or one bounded band. Otherwise take a diagonal subsequence with $`\eta\downarrow0`$, contradicting §2. In each band greedily delete all points covered by a most populated remaining denominator, repeating up to that number of steps. There are only logarithmically many choices of each dyadic parameter. This removes a total of $`O(K H^{-\eta/2})`$ representatives. The remaining counts at each denominator satisfy

```math
n_q(U)\lesssim R H^{-\eta},
```

by the number of representatives and the nonincreasing successive counts.

It follows for some fixed $`c,c_0>0`$ that

```math
\sum_{q\asymp Q}n_q(U)^2\ll K R H^{-c}
  \qquad (R\le K H^{c_0}), \tag{3}
```

also for counts with all offsets up to $`U`$. Indeed if the assertion at actual bands fails for every $`c,c_0`$, on a subsequence $`R\lesssim K`$ and some $`D`$ denominators have counts comparable to $`n`$ with $`D n^2\gtrsim K R`$. Thus $`D n\gtrsim K H^\eta`$ by the revised individual bound. This is exactly the input for (2) in the cited count, with $`R`$ in place of its $`P`$. In particular $`K'`$ points of comparable degree $`z`$ can be selected with

```math
K' z\asymp_* D n,\qquad z\gtrsim H^\eta,\qquad
D\lesssim K'^2 z^2/(K R).
```

Apply [§§2–4 of that proof](../square-root-grid/occupancy.md#2-counting-witnesses). Only polynomial size bounds, $`R/X`$ saving a fixed power and the bound for $`K^3/X^2`$ are used there. The witness size is $`\asymp_* Q R/X`$, and the two final ratios are bounded up to subpowers by $`K^3/X^2`$ and $`(K^3/X^2)^{1/4}`$. Both tend to zero by (1), a contradiction. Summing over smaller offsets by Cauchy–Schwarz gives (3) after a possible decrease in $`c`$.

## 4. The prime graph

At each remaining representative choose a dyadic band of individual prime values contributing $`\gtrsim1`$ by the triangle inequality in $`S`$. There are logarithmically many bands since values below $`H^{-2}`$ in absolute value are negligible in total. We may now retain $`\asymp_* K`$ representatives having a common number $`\ell`$ of prime choices up to constant factors with

```math
|D_{1,p}(t)|\gtrsim 1/\ell,\qquad
H^\zeta\lesssim\ell\ll P.
```

Keep exactly $`\ell`$ such primes at each after rounding down. Draw an edge from the point to the bin containing $`pt`$ for each of its primes, using bins of length comparable to $`P/X`$. By (3) of [Individual](individual.md#2-shorter-sums) the number of bins in use is $`\lesssim K\ell^2/P^2`$.

Prune until each remaining vertex has degree $`\gtrsim\ell`$ on the left or $`\gtrsim P^2/\ell`$ on the right. One may use $`\ell/4`$ on the left and a sufficiently large subpower divisor in the threshold on the right. By counting deleted edges once at their first deletion, a fixed fraction of edges survives. There are $`\gtrsim K`$ left vertices remaining.

Choose a fixed positive integer $`m`$, passing to a subsequence as needed, such that

```math
D=P^m,\qquad
H^{\epsilon/20}\sqrt K\le D\le H^{\epsilon/10}\sqrt K.
```

This is possible by the bound on $`\gamma`$. In particular $`K/D^2`$, $`D^2/X`$ and $`K D/X`$ all save fixed powers by (1) and $`K\ge1`$. We count paths of $`m`$ successive double steps, each from a point $`t`$ to a bin and back to a point $`t'`$. At one step with forward and reverse labels $`a,b`$ and bin representative $`s`$, choose the branch integers $`J,J'`$ with

```math
a t-s=J+O(P/X),\qquad b t'-s=J'+O(P/X).
```

Use representatives in $`[0,1)`$. With $`A_0=B_0=1`$ and $`C_0=0`$ the recurrence is

```math
A_i=a A_{i-1},\qquad B_i=b B_{i-1},\qquad
C_i=a C_{i-1}+B_{i-1}(J-J').
```

Take $`a`$ different from all previous labels, costing only $`O(m)`$ of the forward choices. Maintain $`(A_i,B_i,C_i)=1`$ as follows. A prime dividing all three would have to be $`b`$, by induction and the fresh choice of $`a`$. If $`b\mid B_{i-1}`$ then $`b\mid A_{i-1}`$ would give $`b\nmid C_{i-1}`$ and hence $`b\nmid C_i`$. For each possible $`b\mid A_i`$ with $`b\nmid B_{i-1}`$ avoid the single residue $`J'\bmod b`$ making $`C_i`$ divisible by $`b`$. This costs $`O(1)`$ choices per such $`b`$, since $`|J'|=O(P)`$ and for each $`b,J'`$ the point $`t'`$ is specified to within $`O(1/X)`$. The reverse degree is $`\gtrsim P`$, so both exclusions are affordable. We obtain $`\gtrsim K D^2`$ paths.

## 5. Endpoint count

Each path supplies a record $`(t_0,t_m,A_m,B_m,C_m)`$ with primitive coefficients, $`A_m,B_m\asymp D`$ and

```math
|A_m t_0-B_m t_m-C_m|\ll D/X.
```

Each record comes from at most subpower many paths by [the path rules](../square-root-grid/paths.md#3-path-rules) with no copies and the parameter $`R`$ there equal to one. Indeed the labels are fixed up to divisor losses, and the prefix and suffix approximations at each intermediate point have coprime coefficients $`B_i,A_m/A_i`$ by the fresh forward labels. Cross multiplying the two differences from any fixed possibility gives error $`O(D/X)=o(1)`$, so each point is specified modulo one to within $`O(1/X)`$. Its forward label specifies the next bin.

This contradicts [the endpoint bound](../square-root-grid/paths.md#2-the-endpoint-bound), again with its copy parameter one. For precision, the only numerical comparisons needed there are $`K/D^2`$, $`K D/X`$ and $`D^2/X`$ saving fixed powers. Rank at most one costs $`\lesssim K^2`$ records. Rank three costs $`\lesssim K^2 D^3/X`$. At rank two with dyadic count $`g`$ of all lattice points in the coefficient window, a contribution $`\gtrsim K D^2`$ would give $`\gtrsim K R`$ endpoint pairs with

```math
\|\Delta t_0\|,\|\Delta t_m\|\lesssim R/X,\qquad
1\le\Delta\lesssim R,\qquad R=D^2/g\lesssim K
```

by the triangulation there. The number of such pairs is $`\lesssim K R H^{-c}`$ by (3). In detail split $`\Delta\asymp E`$, reduce the corresponding approximations to denominators $`q\mid\Delta`$ and use offsets up to $`\lesssim R/E`$. Cauchy over divisors and then (3) at $`Q\lesssim E`$ and $`U\asymp_*\max(1,R/E)`$ cost

```math
\lesssim \sum_{Q\lesssim E} (E/Q) K Q U H^{-c}
  \lesssim K R H^{-c},
```

where $`Q`$ runs over dyadic scales and the subpower enlargements are allowed by $`c_0>0`$. This proves (2).

## 6. Large individual terms on a small set

We record a consequence of the path argument that needs only a single set $`V_1`$ and the scales, including (1). For each fixed $`\beta>0`$ and $`0<a<\beta/4`$, there is a $`c>0`$ such that for every measurable set $`E`$ of measure at most $`H^{-\beta} M/N`$,

```math
\sum_p |E\cap\{|D_{1,p}|\ge H^{-a}\}|
  \ll H^{-c} M/N. \tag{4}
```

We first use a bound valid on **arbitrary** sets of $`\asymp_* K'`$ representatives at mutual distances $`\gg1/X`$, where $`1\le K'\lesssim K`$. At each band $`R\lesssim K'`$ the estimate corresponding to (3) without any deletions is

```math
\sum_q n_q(U)^2\lesssim K' R.
```

Indeed at each denominator spacing gives $`n_q(U)\lesssim Q U=R`$. If the asserted bound fails by a fixed power on a subsequence, after dyadic selection $`D n^2\gtrsim K' R H^\eta`$ for some fixed $`\eta>0`$, so $`D n\gtrsim K'H^\eta`$. This gives the same contradiction as in §3 with $`K'`$ in place of $`K`$, again using $`(K')^3/X^2\lesssim H^{-\epsilon}`$.

If (4) fails, pass to a sequence with left side $`\gtrsim M/N`$, and select a dyadic range $`\asymp\ell`$ of the number of such primes per point, on a subset of $`E`$ of measure $`\gtrsim M/(N\ell)`$. Necessarily $`\ell\gtrsim H^\beta`$. Choose $`\asymp_*K'`$ points from this subset at mutual distances $`\gg1/X`$, with $`K'=K/\ell`$. This is possible by the measure bound and $`K\ge H^{2\epsilon}\gg P`$.

Use the same prime graph as in §4 with exactly $`\ell`$ labels per point. Now (3) of Individual bounds the bins in use by $`\lesssim K H^{2a}/P^2`$. Thus pruning gives degrees $`\gtrsim\ell`$ on the left and $`\gtrsim P^2 H^{-2a}`$ on the right. The latter grows by a fixed power since $`H^\beta\lesssim P`$. With the same $`m,D`$ the path argument supplies at least

```math
\gtrsim K'D^2 H^{m(\beta-2a)}
```

records. But the proof in §5 using the bound for arbitrary sets gives at most $`\lesssim K' D^2`$. Indeed for any rank two count contributing $`\gtrsim K'D^2`$ records one has $`R=D^2/g\lesssim K'`$ by the number of point pairs, and hence at most $`\lesssim K' R`$ endpoint pairs. Each costs $`O(g)`$ records. This contradiction proves (4).
