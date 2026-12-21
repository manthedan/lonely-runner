# Almost covers and given translates

[Main results and proof index](README.md)

Use [the tight families and winning masses](costs.md#1-tight-families-and-winning-centers). An almost cover has $`p_N\to0`$.

## 1. If the tight family almost covers

Suppose $`p_N(S)\to0`$. Then eventually one $`L_i`$ has more than $`.51N`$ labels, and this $`L_i`$ almost covers. The index may depend on $`N`$, but it can be chosen from a fixed finite set.

Indeed use each sufficiently large fixed cutoff $`C`$ in (1) of [the setup](costs.md#1-tight-families-and-winning-centers). The miss probability $`p_N(S_C)`$ is at most $`p_N(S)+2|S\setminus S_C|/N`$. By [the phase comparison](phases.md#1-a-fixed-window) the product torus for $`S_C`$ has miss probability $`p_N(S_C)+o(1)`$. This eventually falls below the absolute threshold in the [common-start corollary of the torus theorem](../torus-lines/README.md#the-direction-that-almost-covers). Thus one direction has more than $`.51N`$ rows and has miss probability at most $`50 p_N(S_C)+o(1)`$.

Every transverse direction contains $`o(N)`$ rows by [the multiplier bound](phases.md#2-how-many-rows-can-point-in-one-direction). The indicated direction is therefore the linear part of some $`U_i`$ in this cutoff. The comparison for these finitely many sublists gives

```math
|L_i|>.51N,\qquad p_N(L_i)\le50 p_N(S_C)+o(1).
```

Take one cutoff giving the size conclusion. This identifies $`i`$ uniquely for each sufficiently large $`N`$ since the parts are disjoint. Every larger fixed cutoff must give the same index for large $`N`$. Sending $`C`$ to infinity proves the assertion. No condition on $`W`$ is needed here.

## 2. The size of the largest linear part

Suppose $`V=S\sqcup W`$ almost covers, with $`W`$ satisfying [the window condition (2)](costs.md#1-tight-families-and-winning-centers). Take subsequential limits

```math
p_N(S)\to P,\qquad M_V(W)\to m,\qquad |S|/N\to x,
  \qquad |L_i|/N\to \ell_i,\qquad \ell=\max_i\ell_i.
```

The maximum is attained if positive, by summability. Use zero for an empty family. Suppose $`P>0`$ and $`x>.4725`$. The [remainder bound](pressure.md) then gives

```math
2(1-x)\ge m\ge 1+P^2/2.
```

Thus $`x<1/2`$. In particular $`|S|\le .51N`$ eventually, so $`P\ge10^{-6}`$ by the [two percent measure bound](../../../README.md#a-two-percent-gain-in-the-lonely-runner-problem), since $`1/N\le.51/|S|`$. This gives

```math
x\le 1/2-2.5\cdot10^{-13}. \tag{1}
```

There is a second restriction. For every fixed cutoff apply [the torus estimate](torus.md#1-two-circles) to all rows at once, taking the horizontal event to be certain and putting all the coordinates into the second block. Use the combined width of each direction. The estimate is nonincreasing in each width. Indeed it factors as $`(1-b)_+(1-s+b)_+`$ where both $`b=\max(s/2,\max_i w_i)`$ and $`s-b=\min(s/2,\min_i\sum_{j\ne i} w_j)`$ are nondecreasing. Thus one can enlarge each width to twice the number of its rows divided by $`N`$.

The sum of these enlarged widths tends to $`2x`$ after removing the cutoff. Their maximum tends to $`2\ell`$, since [every transverse direction](phases.md#2-how-many-rows-can-point-in-one-direction) has $`o(N)`$ rows at fixed cutoff. More precisely, for any fixed truncation the error in the largest normalized count of linear labels from omitting the tail is at most its normalized size. The same controls the omitted parts in taking maxima over all $`i`$. By tightness, continuity and [phase comparison](phases.md#1-a-fixed-window) we get

```math
\sqrt{2-4x}\ge P\ge(1-x)^2-(2\ell-x)_+^2. \tag{2}
```

Indeed the two factors at $`s=2x`$ and $`b=\max(x,2\ell)`$ are nonnegative.

Let $`y_*`$ be the root in $`(0,1)`$ of $`2y=1+y^4/2`$. The function $`2y-1-y^4/2`$ is strictly increasing on $`[0,1]`$ and changes sign there, with

```math
.482000<1-y_*<.482001.
```

For $`1-y_*<x<1/2`$ the difference $`(1-x)^2-\sqrt{2-4x}`$ is positive. Therefore (2) requires

```math
\ell\ge f(x):=\frac{x+\sqrt{(1-x)^2-\sqrt{2-4x}}}{2}>\frac x2. \tag{3}
```

This function is increasing on the indicated range, as the derivative of the difference under the outer square root is $`-2(1-x)+2/\sqrt{2-4x}>0`$.

## 3. Given translated arithmetic progressions

Fix $`k\ge1`$ and $`C>0`$. Allow arbitrary positive integer steps $`g_1,\ldots,g_k`$ and integer translates $`h_1,\ldots,h_k`$, depending on $`N`$. Put

```math
\begin{aligned}
  G&=\bigcup_{i=1}^k (h_i+g_i[CN]),\\
  D_i(T)&=\{v\in\mathbb N:v\le T N g_i,\quad g_i/\gcd(g_i,v)\le T\}.
\end{aligned}
```

Suppose $`V`$ almost covers.

Write

```math
Q_i=\max\left(\frac{g_i}{\gcd(g_i,h_i)},
  \frac{|h_i|}{N\gcd(g_i,h_i)}\right).
```

Assume $`\liminf |V\cap G|/N\ge\alpha`$ for some $`1-y_*<\alpha<1/2`$. We show that on a further subsequence of every subsequence there is a fixed $`i`$ with

```math
Q_i=O(1),\qquad
  \liminf |V\cap(h_i+g_i[CN])|/N\ge(\alpha-.4725)/k. \tag{4}
```

For any $`T_N\to\infty`$, on this further subsequence we have

```math
\liminf |V\cap D_i(T_N)|/N\ge f(\alpha). \tag{5}
```

Furthermore if $`\alpha>1/2-2.5\cdot10^{-13}`$, we have

```math
p_N(V\cap D_i(T_N))\to0. \tag{6}
```

Start with any subsequence and use the [reduction of the given steps and translates](../averaged-shifts/application.md#3-given-translated-arithmetic-progressions). We recall the choices to specify the output.

After extraction put steps whose ratios are fixed rationals in one group, with the reduced heights of ratios between groups tending to infinity. In each group take the gcd $`g`$ of its steps as the one-dimensional base. Each step in the group is a fixed integer multiple of $`g`$. Process its translates in sequence. Given the offsets $`h`$ already kept, for the next translate $`H`$ pass to a further subsequence with a relation

```math
s H=g j+h^T k,\qquad s+|j|/N+|k|=O(1),\quad s\ge1
```

in integers if possible. If this is impossible append $`H`$ to the offsets. This leaves no nonzero relation of bounded scaled length, precisely the one-dimensional hypothesis, and distinct groups are noncomparable. Substitution and clearing bounded denominators show that a fixed rational window in each group contains all positive speeds of its given progressions.

Intersect $`V`$ with the union of these windows at a cutoff tending sufficiently slowly to infinity. Assign to each included label its first available window, breaking ties arbitrarily. This gives a tight family $`S`$ with $`V\cap G\subseteq S`$ eventually and with (2) of [the setup](costs.md#1-tight-families-and-winning-centers) for $`W=V\setminus S`$. Indeed take limits of the fractions in the nested unions at every fixed cutoff, then increase the cutoff so slowly that the resulting fraction tends to the supremum. Extract any other limits used in §2.

We have $`x\ge\alpha`$. We find a group with a linear part $`L_*`$ satisfying

```math
\liminf |L_*|/N\ge f(\alpha),\qquad
  \liminf |L_*\cap G|/N\ge\alpha-.4725.
```

* If $`P>0`$, the largest limiting density of a linear part is at least $`f(x)\ge f(\alpha)`$ by (3). Use such a part. The intersection has lower limiting fraction at least $`\alpha+f(x)-x>\alpha-.25`$ since both sets lie in $`S`$, $`x<1/2`$ and $`f(x)>x/2`$.
* If $`P=0`$, §1 gives one linear part that almost covers, after extraction to fix its index. It eventually has more than $`.5275N`$ labels by the [5.5 percent bound](../../../gain55-preprint/README.md), so the intersection has the required size since $`|V|\le N`$. Here $`f(\alpha)<1/2`$. By (1) this is the only case if $`\alpha>1/2-2.5\cdot10^{-13}`$.

Let $`g`$ be this group's base. At each fixed cutoff the labels of $`L_*`$ are positive integers $`v=g j/s`$ with $`j=O(N)`$ and bounded $`s`$. Their intersection with the progression of any index outside this group has size $`o(N)`$. Indeed fix $`s`$ and multiply through by $`s`$. The common values then lie in an interval of length $`O(N\min(g,g_i))`$ and have spacing at least $`\operatorname{lcm}(g,g_i)`$. Use divergence of the reduced step height and sum over the bounded choices. By tightness the same conclusion holds for the full $`L_*`$.

Thus after a further extraction one index $`i`$ inside the group has lower limiting intersection fraction at least $`(\alpha-.4725)/k`$. Write $`g_i=c g`$ with $`c`$ a fixed positive integer. At a sufficiently large fixed cutoff the intersection is eventually nonempty. One equality $`h_i+g_i l=g j/s`$ gives

```math
c s h_i=g_i(j-c s l).
```

Consequently $`g_i/\gcd(g_i,h_i)\le c s`$ and $`|h_i|=O(N g_i)`$, proving (4). At every fixed cutoff $`g_i\mid c s v`$ and $`v=O(Ng_i)`$ on the linear part, so that cutoff eventually belongs to $`D_i(T_N)`$. Use tightness and the union bound on the rest. This proves (5) and, in the indicated range, (6).

In particular if $`Q_i\to\infty`$ for every $`i`$ then

```math
\limsup |V\cap G|/N\le1-y_*.
```

Otherwise one could use any fixed $`\alpha`$ strictly between $`1-y_*`$ and the smaller of this limsup and $`1/2`$ on a subsequence.

There is also a mass condition sufficient for $`\min_i p_N(V\cap D_i(T_N))\to0`$, with no requirement on the number in $`G`$. Namely it suffices that $`\limsup M_V(V\setminus G)\le1+\delta/2`$ with the absolute constant $`\delta`$ from [the averaged family alternative](../averaged-shifts/application.md#2-a-family-alternative). For this, use the same group construction. That alternative gives one group that almost covers, since $`M_V(W)\le M_V(V\setminus G)`$ eventually. Now §1 applies to this group and the fixed-cutoff argument works at any representative index. This argument does not use (4).

## 4. The length of a linear grid

For integer $`T\ge1`$ all labels in $`D_i(T)`$ are in

```math
\frac{g_i}{\gcd(g_i,T!)}[N T\,T!],
```

since $`g_i\mid T!v`$. In (6), given any $`H_N\to\infty`$ we may choose $`T_N\to\infty`$ so slowly that $`T_N T_N!\le H_N`$. Thus one grid of length at most $`N H_N`$ almost covers, with step a divisor of one of the prescribed steps and quotient at most $`H_N`$.

Here is a finite formulation. Fix $`k,C,\epsilon>0`$ and $`1-y_*<\alpha<1/2`$. There are $`\eta>0`$ and an integer $`T`$ such that, for all sufficiently large $`N`$, if $`p_N(V)<\eta`$ and $`|V\cap G|\ge\alpha N`$, then for some $`i`$

```math
\begin{aligned}
  Q_i&\le T,\qquad |V\cap(h_i+g_i[CN])|\ge(\alpha-.4725-\epsilon)N/k,\\
  |V\cap D_i(T)|&\ge(f(\alpha)-\epsilon)N.
\end{aligned}
```

If $`\alpha>1/2-2.5\cdot10^{-13}`$ then one also has $`p_N(V\cap D_i(T))<\epsilon`$ and $`|V\cap D_i(T)|>.5275N`$ at this index. Indeed apply (4)–(6) to a putative failing sequence with $`\eta\to0`$, $`T\to\infty`$. In the last case the size conclusion follows from the 5.5 percent bound. We may enlarge $`T`$ to include all positive speeds in this progression in $`D_i(T)`$, since $`|h_i|\le Q_i N g_i`$ and $`g_i/\gcd(g_i,h_i+g_i l)\le Q_i`$.

For the explicit instance $`\alpha=.482001`$ we have $`f(\alpha)>.24175`$, using $`(1-\alpha)^2-(2\cdot.24175-\alpha)^2>\sqrt{2-4\alpha}`$. Thus one fixed $`T`$ depending only on $`k,C`$ works with the two cardinality thresholds $`.0095N/k`$ and $`.24175N`$.
