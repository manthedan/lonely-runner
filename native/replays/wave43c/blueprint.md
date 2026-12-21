# Wave 43C · Finite delay and a free initial interval

Path A2 and B. [Perarnau–Serra, Problem 7](https://arxiv.org/abs/2409.20160v3) remains unresolved here. No priority claim.
Let $`k`$ denote the number of increasing positive integer speeds. We seek strict avoidance of closed arcs of length $`Q`$ centered at arbitrary phases, one for each speed, with $`Q=2/(k+1)`$. Unshifted means centers zero.

## THM_W43C_DELAY

Start on any interval of length $`W>0`$ where omitted runners are already safe almost everywhere. Number the remaining speeds $`w_1<\cdots<w_n`$, with $`n\le k`$. Use normalized length. Choose integer $`h\ge1`$, put $`q=2/k`$, and set

```math
P_i=1\quad(i\le0),\qquad P_i=P_{i-1}-qP_{i-h},\qquad
E_i=\frac{q}{Ww_i}\left(1+\sum_{1\le j\le i-h}(Ww_j+2)\right).
```

If all $`P_i`$ through $`n`$ are positive, surviving proportion is at least $`P_n-\sum_i E_i`$. On the full unit interval use instead $`E_i=q\sum_{1\le j\le i-h}w_j/w_i`$.

Indeed the survivors after $`i-h`$ tests have at most the parenthesized number of components by counting removed arcs. On each interval the new hit length exceeds its mean prediction by at most $`Q/w_i`$ by removing whole periods. On the circle use the sum of old speeds for the component count, with zero error for the untouched circle. Thus survival $`S_i`$ with initial history one satisfies $`S_i\ge S_{i-1}-qS_{i-h}-E_i`$. This keeps the whole old set and discards only recent constraints when charging a hit.

For rigor let $`r_i=S_i-S_{i-1}+qS_{i-h}`$. Substitution gives $`S_n=P_n+\sum_{i=1}^n r_i P_{n-i-h+1}`$ since the impulse stays one for the first $`h`$ terms including its start. These weights lie in $`[0,1]`$, proving the bound.

## THM_W43C_WINDOWS

For fixed $`d>0`$, $`h=\lceil dk\rceil`$, the following convergence is uniform for $`0\le i\le k`$ with $`t=i/k`$.

```math
P_i=1+\sum_{j\ge1}(-q)^j\binom{i-(h-1)(j-1)}{j}
  =F_d(t)+O_d(1/k),\qquad F_d(t)=1+\sum_{j\ge1}\frac{(-2)^j}{j!}(t-(j-1)d)_+^j.
```

Here top below bottom gives zero. Count subsets with successive index gaps at least $`h`$ by compressing gaps, or separate those using the last index to obtain the recurrence. Only boundedly many terms contribute for large $`k`$, and expanding each falling factorial proves the estimate including within bounded index distance of a breakpoint. With history one, $`F_d'(t)=-2F_d(t-d)`$ for positive times. Thus positive values at successive mesh endpoints and the final point certify positivity and decrease throughout by induction.

For either row below require $`w_i/w_{i-h}\ge k A_k`$ whenever $`i>h`$, where $`A_k\to\infty`$. No individual gap condition is needed for this window test.

* Full circle, arbitrary shifts, $`n=k`$, $`d=21/100`$. Then $`F_d(1)>1/2000`$ and survival exceeds $`1/2000`$ eventually since total error is at most $`2/A_k`$. In particular consecutive ratios at least $`1+(100/21+\epsilon)\log(k)/k`$ suffice for fixed $`\epsilon>0`$ by taking logarithms.
* Interval, $`n\le 11k/20`$, $`d=3/10`$. Require also $`\sum_i 1/(Ww_i)=o(k)`$. Then $`F_d(11/20)=1/40`$ and survival exceeds $`1/50`$ eventually. Indeed the terms from old speeds cost at most $`2/A_k`$, and for $`i>h`$ we have $`1/(Ww_i)\le 1/(k A_k Ww_1)=o(1/A_k)`$, giving total extra component cost $`o(k/A_k)`$ by this crude estimate. More sharply, $`\sum_{i>h}1/(Ww_i)\le\sum_j 1/(k A_k Ww_j)=o(1/A_k)`$, so the extra cost vanishes.

## THM_W43C_MIXED

Unshifted, writing $`a=\min V`$, $`b=\max V`$, time $`1/(a+b)`$ gives distance at least $`a/(a+b)`$, sufficient for $`b\le ka`$, strict for $`b<ka`$. A lower gap bound alone gives no upper ratio bound.

Suppose all consecutive ratios are at least $`1+u/k`$, where $`u\to\infty`$, $`u=o(\log k)`$. Omit all speeds at most $`ka/2`$. If these comprise at least $`9k/20`$ and the remaining tail passes the second window test, strict LRC holds eventually. Indeed take the interval from $`1/((k+1)a)`$ to $`2/((k+1)a)`$. Omitted phases are safe except possibly at endpoints. The reciprocal sum is at most $`2(k+1)(1+k/u)/k=o(k)`$ by geometric summation. Thus strict good measure exceeds $`1/(50(k+1)a)`$. This includes a majority tail, beyond a single union bound even with exact uniform-factor decoupling.

For example take multiples of twenty for $`k`$, first $`9k/20`$ terms geometric with ratio $`1+\lceil u\rceil/k`$, then start the tail at $`ka`$ with ratio $`1+4\lceil\log k\rceil/k`$ and clear denominators. Prefix span is $`k^{o(1)}`$ and the tail window ratio is $`k^{6/5+o(1)}`$. More generally, with no tail window condition, omitting at least $`(1/2+\eta)k`$ for fixed $`\eta>0`$ suffices by the same interval with $`h=k+1`$ and $`P_n=1-2n/k`$. This holds in particular if $`b/a\le(k/2)(1+u/k)^{\lfloor(1/2-\eta)k\rfloor}`$ for $`0<\eta<1/2`$ by stepping backwards.

## BARRIER_W43C_PACK

For integer $`s\ge 4`$ put $`m=2^{s^2}`$, $`k=5sm`$. Use blocks $`D_j=3^j\{m,\ldots,2m-1\}`$ for $`0\le j<5s`$. Multiply the last $`3s`$ blocks by $`k^2`$. Minimum ratio is at least $`1+2s/k`$, with $`2s=o(\log k)`$ diverging. Each cluster has span below $`k`$ and each dyadic band meets at most two blocks. Total span exceeds $`k`$. Only the first cluster is omitted by the mixed test.

The tail alone has $`3k/5`$ terms within factor $`k`$. Any delay requiring factor at least $`k`$ across every retained pair needs $`h\ge 3k/5`$, so $`P_i=1-2i/k`$ reaches zero. Even dropping the ratio requirement cannot save the stated error certificate on this tail or the full circle. Positive history requires $`h<k/2`$ when testing at least half. For the last $`k/20`$ indices (round down), at least $`k/20`$ old tail terms contribute ratios at least $`1/(2\cdot3^{3s})`$ each. The summed error diverges. This obstructs this estimate only.

For every within-block triple, cancel its scale. The $`(k+1)^3`$ coefficient vectors in $`\{0,\ldots,k\}^3`$ give integer dot products in $`[0,6mk]`$. Differences from one member of a largest fiber give at least $`(k+1)^3/(6mk+1)-1`$ distinct nonzero relations of height at most $`k`$. Thus the Wave 41B average (zero coordinates allowed) is at least

```math
\frac{5s\binom m3}{\binom k3}\left(\frac{(k+1)^3}{6mk+1}-1\right)\longrightarrow\infty.
```

Indeed this grows at least proportionally to $`k/s`$. Hence the sufficient cutoff $`1/30`$ at height $`400(k+1)`$ cannot follow from these gaps. This counts vectors, not primitive directions. Neither obstruction implies failure of LRC. The replay checks exact finite certificates and examples, while the limits follow from the proofs above.
