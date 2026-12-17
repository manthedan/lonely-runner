# Returning from the auxiliary rows at thirteen

[Main results and proof index](../../README.md)

Use the [threshold estimates](project.md), the [auxiliary cyclic coordinate](angles.md#2-simple-visible-prime) and the [row and test notation at thirteen](../small/thirteen.md). As in the latter proof we empty whole rows over $`\gamma_x\ge.295`$, keeping the full shape of each other row in its threshold. The support on each retained label lies in an arc of span at most four.

We will use two distributions. The original distribution takes $`x`$ uniform in $`H`$ and an independent uniform threshold $`t\in(0,1)`$. The auxiliary distribution takes $`x,\theta`$ uniform in $`H\times C`$ and uses the threshold $`T(\theta)`$ of the auxiliary construction. Write $`\mathbb E,\mathbb E'`$ for the two expectations. The labels of a good sample in any marker test have the same negation-invariant marginals for the two endpoints. In the original distribution pair the thresholds $`t,1-t`$. In the auxiliary distribution use two coordinates with the prescribed sum, as in §2 of that construction.

## 1. Feature bounds

Relative to the proof at thirteen, change the cut between high and low to $`Z_0\ge1/5`$ and $`Z_0<1/5`$, respectively. Here $`Z_0`$ is the mean density on the zero column before trimming. By [§3 of the threshold estimates](project.md#3-orientation), the column inequalities in (4) of that proof hold already at this cut. All other feature bounds in (2) there hold for the original distribution. In particular the high case marker tests 1–4 apply verbatim. Their markers are contained in the supports, and each conclusion excludes such a marker at any threshold over a qualifying label. Thus

```math
\mathbb E I<.125\quad\text{in the high case},\qquad
\mathbb E I\le(1.154+.2)/3-.333<.1184\quad\text{in the low case}.
```

For the auxiliary distribution use

```math
\mathbb E'(4-r)\le-.306,\qquad
\mathbb E'I\le
\begin{cases}
  .130 &\text{high},\\
  .124 &\text{low}.
\end{cases} \tag{1}
```

Indeed the first follows by removing the initial $`1/26`$ of the thresholds from rows of size at most five, with original mean at least $`4.333`$. The second follows by multiplying the original bounds by $`26/25`$. The remaining upper bounds on the feature means are unchanged. Coordinates 3–10 of the marker test are nonincreasing in the threshold after trimming, using the size cap at five. For coordinate 3 use the improved low bound $`.2`$.

## 2. An initial arc containing the whole support

Use active rows in the auxiliary distribution as in [the center construction at thirteen](../small/thirteen.md#4-lifting-the-centers), namely $`I=0`$ and $`\gamma'_x\le.065`$. By (1) their missing fraction is below $`.130+.009=.139`$ in the limit, so the bound $`.145`$ in that calculation works. All regular triangles satisfy the zero-sum restrictions by the auxiliary construction. Thus the center proof gives $`\phi`$ on $`G_0`$ with the required real lifts on these active rows.

Use [the angular tests](../small/thirteen.md#5-angles) with the auxiliary distribution and the updated feature bounds. For the marker in mode 5 take its actual added coordinate. For a singleton marker in mode 6 take the added coordinate $`\theta_*`$ from the auxiliary construction. Thus every good edge qualifies for the respective test. Use the original thresholds for the **angles**, namely $`T_U=3.25-.30\cdot1_{\{j_U=0\}}`$. These are distinct from the density thresholds $`T(\theta)`$.

The integer checker [synthetic.cpp](synthetic.cpp) using [synthetic.dat](synthetic.dat) verifies mode 5 for all 104 active shapes in both cases, then mode 6 for all thirteen singleton markers in both cases on the shorter interval $`[0,2.5]`$. As in the earlier proof, (6) there holds under feature bounds with errors tending to zero, by the strict slack in every certificate. We obtain

```math
g\in B_x(0),\quad\gamma_x\le.208
  \quad\Longrightarrow\quad
\|\phi(g)/13\|>2.5/13. \tag{2}
```

## 3. A common real lift for the original threshold rows

Return to the original distribution and its active rows $`U`$, with $`I=0`$ and $`\gamma'_x\le.065`$. They lie over $`\gamma_x<.208`$. Take the unique lifts in $`(2.5,10.5)`$ of the values of $`\phi`$ at their entries, by (2). Since the excluded arc has length five while the entire row has span at most four, these lifts are the initial lift $`L_U`$ plus the occupied offsets. This follows also by subtracting the initial lift from any subsequent one. The required offset is at most four, while subtracting thirteen from it would yield a difference of at most $`-9`$, impossible. Thus

```math
L_U+L_{-U}=13-w_U.
```

Here and below the lifts depend also on the label of the row.

In mode 5 choose the active marker $`M`$ minimizing $`L_M-T_M`$, now over all original active rows, and put $`s=L_M`$. For a good pair of active endpoints $`U,V`$ the three shapes avoid all zero-sums except possibly the triple of zero entries by the complementary threshold argument. The triangle enumeration in [the earlier checker](../small/check13.cpp) thus applies to their initial positions and spans. Write

```math
B=L_M+w_M/2+L_U+w_U/2+L_V+w_V/2.
```

Modulo thirteen, $`B`$ lies in $`[3,10]`$ by the triangle bound $`|D|\le3.5`$ there. Indeed the three horizontal labels sum to zero, and $`\phi`$ takes value one on the vertical step. Each span is at least two. Each lifted center therefore lies in $`(3.5,9.5)`$ by (2), giving $`10.5<B<28.5`$. Consequently $`16\le B\le23`$, precisely the branch used in mode 5. Explicitly, if $`d=13-s-L_U-L_V`$, $`J`$ is the sum of initial positions and $`w`$ is the sum of spans, then

```math
-2d=((2J+w)\bmod26)-w.
```

All the original feature and mask bounds for modes 5–7 hold under the original distribution, since the improved low bound on $`I`$ is less than $`.136`$. The averaged endpoint identity uses only the negation rule above. Thus these three original tests give [the full angular conclusion (1) at thirteen](../small/thirteen.md), for every point of the support at qualifying labels. This proves the input needed for the vacancy argument.
