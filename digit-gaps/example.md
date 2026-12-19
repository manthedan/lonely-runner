# When a large digit score coexists with large gaps

[Statement and proof index](README.md)

We exhibit a fixed positive lower bound in [the erasure comparison (2)](erasing.md) with $`A=D_\xi(V)`$, a full budget $`|V|=N`$, and $`p_N(V)`$ bounded below by a positive constant. Consequently the word prediction result can hold even when there is no almost cover. The mechanism here is a translated arithmetic progression in $`B`$ despite all its pairs having large reduced height.

## 1. The lists

Fix $`0<\xi<1`$ and let $`N`$ tend to infinity through multiples of $`400`$. Take

```math
A=[1,N/4]\cap\mathbb Z,\qquad r=N/100,\qquad
b_j=N^3+j,\quad H_i=N^{8i}.
```

Put

```math
R=H_1\{b_j:1\le j\le r\},\qquad
S=H_1\{b_j:r<j\le5r/4\}.
```

Split the remaining $`N-|A|-|R|-|S|`$ labels as evenly as possible over four groups. A group of size $`m_i`$ takes the labels $`H_i b_j`$ for $`1\le j\le m_i`$, with $`i=2,3,4,5`$. Write $`B`$ for the union of these groups and $`R,S`$, and let $`V=A\cup B`$.

In any one of the translated groups, including the combined $`R,S`$, the gcd before multiplication by $`H_i`$ of two different labels is at most $`N`$. Thus the reduced ratio height is at least $`N^2`$. Between different groups, or between them and $`A`$, it is at least the ratio of the larger to the smaller label, hence $`\gg N^8`$. Therefore $`D_\xi(V)=A`$ for large $`N`$, with $`\gamma=|F|\ge1/2`$ for the times $`F`$ missed by $`A`$.

Here is the approximation by separate time averages used below. Take indicators on $`A`$ and on each of the five remaining groups determined by arbitrary Boolean tests of the ordinary hits within the group. In the product, replace the factor of largest $`i`$ by its time average. It has period $`1/H_i`$, and the other indicators have at most $`O(N^4 H_{i-1})`$ total boundary points, with $`H_0=1`$. The error is $`O(N^{-4})`$ by dropping the periods which meet a boundary, then using full periods. Iterate this comparison. Since each of the five remaining groups has size at most $`N/4`$, its probability of a miss is at least $`1/2`$ by the union bound. We get

```math
p_N(V)\ge2^{-6}-o(1).
```

## 2. The useful times of an erased speed

First work on $`R,S`$ alone, dividing by $`H_1`$. Write $`G`$ for the event that all of $`b_1,\ldots,b_r`$ miss. The two-term union estimate gives

```math
\Pr(G)\le 1-2r/N+2(r/N)^2+o(1).
```

Indeed each pair contributes at most $`4/N^2`$ away from coincident centers by the decreasing overlap kernel, plus $`2/(N H(b_i,b_j))\le2/N^3`$ at the common centers.

For $`r<j\le5r/4`$ condition on an ordinary hit at $`b_j`$. Then $`t=(m+z/N)/b_j`$ for independent uniform $`m\bmod b_j`$ and $`z\in[-1,1]`$. Each earlier test $`b_i`$ requires $`\|z/N-dt\|\le1/N`$ with $`d=j-i`$. For each fixed $`z`$ its probability is $`2/N+O(N^{-2})`$, since $`dt`$ is uniform on a translated grid of step $`\gcd(d,b_j)/b_j\le N^{-2}`$.

The earlier tests include disjoint pairs of differences $`d,2d`$ for $`\lceil r/3\rceil\le d\le\lfloor(r-1)/2\rfloor`$. Indeed all these differences lie in $`[j-r,j-1]`$, and the first and second ranges are disjoint. For $`|z|\le1/2`$ the condition $`\|dt\|\le1/(4N)`$ forces both hits. After averaging over $`z`$, the probability of both is at least $`1/(4N)-O(N^{-2})`$. Apply the union bound after grouping these pairs. We obtain, uniformly in $`j`$,

```math
\Pr(G\mid b_j\text{ hits})\ge1-2r/N+r/(24N)-o(1).
```

The difference from the unconditional probability is therefore at least

```math
\Delta-o(1),\qquad
\Delta=1/2400-2/100^2>0.
```

## 3. Restoring the election

Return to the original list. In the formula

```math
d_v=\frac N2\int\chi_v(t)(g_S(t)-\mathbb E g_S)\,dt,
  \qquad v\in S,
```

replacing $`\chi_v`$ by the ordinary hit indicator costs $`O(N^{-1})`$ by the common-center estimate summed over its possible earlier competitors. Replacing the $`B\setminus S`$ test in $`g_S`$ by an ordinary miss of that list can change it only when a winner from $`S`$ suppresses a hit of a larger label from one of the four later groups at the same center. Indeed every suppressed interval lies in that of the winner. Suppression by an $`A`$ winner has no effect since $`g_S`$ already vanishes there. This costs $`O(N^{-7})`$ in measure by the cross-group height bound, negligible even after multiplication by $`N`$.

Now the separate-time calculation of §1 applies, with error still $`o(1)`$ after multiplication by $`N`$. Hence for every $`v\in S`$,

```math
d_v\ge 2^{-5}\Delta-o(1),\qquad
\int g_S(X_S-\mu_S)=\frac2N\sum_{v\in S}d_v
  \ge \frac{\Delta}{6400}-o(1).
```

Thus, with a sufficiently small fixed $`c>0`$, (2) holds. The arguments [comparing the digits](prime.md) and [predicting the word](digits.md) apply from (2) and (3) alone, giving a linear number of labels with the stated logarithmic information lower bound in this example.
