# Short congruences outside a set of multiples

[Main results and proof index](README.md)

Suppose $`V`$ is an almost cover with no positive fraction in a short progression, as in [the main assumptions](README.md). Let $`g=g_N`$ be a positive integer and $`W=V\setminus g\mathbb Z`$. For $`K>0`$ put

```math
\mathcal R_K(g,W)=\#\{(v,w)\in W^2:
av\equiv bw\pmod g,\quad av\ne bw\ \text{for some integers }0<|a|,|b|\le KN\}.
```

Only proper congruences count. Exact equalities of products are omitted.

**Theorem.** Suppose

```math
\limsup_{N\to\infty}\frac{|W|}{N}<\frac{55}{98},
  \qquad \mathcal R_K(g,W)=o_K(N^2)\ \text{for every fixed }K. \tag{1}
```

Then the exact multiples $`V\cap g\mathbb Z`$ still almost cover. Equivalently, under the size hypothesis, along a subsequence where those multiples leave a fixed positive measure uncovered there is some fixed $`K`$ with $`\mathcal R_K(g,W)\ge N^2/K`$ for all sufficiently large indices of that subsequence.

For the equivalent formulation, failure would give increasing indices with $`\mathcal R_j(g,W)<N^2/j`$ for $`j\to\infty`$. This would satisfy (1) by monotonicity in $`K`$.

## 1. The conditional pair calculation

We record an elementary estimate on the uniform lifts $`t=(x+y)/g`$, where $`x\in[0,1)`$ is fixed and $`y`$ is uniform modulo $`g`$. Suppose $`v,w`$ satisfy

```math
av+bw\not\equiv0\pmod g\quad
\text{for every }(a,b)\in\mathbb Z^2\setminus\{(0,0)\},
  \qquad |a|,|b|\le H
```

with $`H/N\to\infty`$. For any two arcs $`I,J`$ of lengths at most $`2/N`$ on the circle,

```math
\Pr_y(vt\in I,\ wt\in J)\le |I||J|+o(N^{-2}). \tag{2}
```

The error is uniform in $`x`$, the arcs and the pair. Indeed use the Fejér kernel

```math
F_H(u)=\frac1H\left|\sum_{a=0}^{H-1}e^{2\pi i a u}\right|^2
```

for integer $`H`$. It has integral one, frequencies of magnitude less than $`H`$ and tail integral $`O(1/(H\lambda))`$ on $`\|u\|\ge\lambda`$ by the sine formula. Put $`\lambda=1/\sqrt{HN}`$. Enlarge $`I`$ by $`\lambda`$ on both sides, convolve its indicator with $`F_H`$ and divide by the integral of $`F_H`$ on $`\|u\|\le\lambda`$. This gives a nonnegative majorant of integral $`|I|+o(1/N)`$. Treat $`J`$ in the same way. The average of the product of the two majorants on these lifts equals the product of their integrals, by the assumed absence of congruences. This proves (2).

## 2. Applying the estimates to departures and arrivals

By [the pruning lemma](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) restrict to a still almost covering sublist satisfying the pair-height condition (2) of [the divisor proof](divisor.md#1-the-core-and-the-outside-intervals). On this sublist, allowing equalities of products as well as proper congruences adds only $`o_K(N^2)`$ pairs for each fixed $`K`$, since an equality with nonzero multipliers forces $`H(v,w)\le KN`$. Let $`\mathcal R_K^+`$ denote the count allowing both kinds of relation on this sublist. Keep the notation $`W`$ for its outside labels.

Choose an integer $`K_N\to\infty`$ slowly enough that $`\mathcal R_{K_N}^+(g,W)=o(N^2)`$. Remove all outside speeds with $`d_v=g/\gcd(g,v)\le K_N N`$. There are $`o(N)`$ such speeds since every two of them count in $`\mathcal R_{K_N}^+`$ with coefficients $`d_v,d_w`$. These deletions preserve almost coverage. They only decrease the set of exact multiples, so proving the result after deletion suffices. Continue to write $`V,W`$ for the resulting lists.

Assume the core $`V\cap g\mathbb Z`$ has projected hole set $`F\subset[0,1)`$ with measure $`P_N\to P>0`$ along a subsequence. Take a further subsequence with

```math
m_N=2|W|/N\to m.
```

Use the [two-time notation](divisor.md#2-intervals-covering-both-times) with $`G=g`$. In particular

```math
J_N(u)=\Pr_x(x\in F,\ x+gu\in F),\qquad
S(u)=\sum_{v\in W}s_v(u),\qquad
s_v(u)=\min(vu,2/N).
```

At $`0\le u\le4/N`$ the departure condition at label $`v`$ is an arc of length $`s_v(u)`$ in the coordinate $`vt`$. It takes the part of $`[-1/N,1/N]`$ from which the displacement $`vu`$ leaves the same lifted interval. The arrival condition is another arc of this length, by translating the endpoint test back by $`vu`$. Tests at endpoints can be made with either convention in all integral estimates.

Each individual arc test at fixed $`x`$ has probability equal to its length up to $`O(1/d_v)`$ since $`vt`$ runs over a translated grid of $`d_v`$ points. The sum of these errors is $`o(1)`$. As in the divisor proof this implies $`m\ge1`$, and the retained mass of the core is at most $`2-m+o(1)`$. Thus, by [the uncovered length bound (11)](../scale-mass/README.md#6-one-scale-must-carry-a-majority),

```math
P\ge G(2-m)
  =1/2-\log(3/2)+(m-1)\log(3/2)+(m-1)^2/2. \tag{3}
```

Use $`B(t,u),C(t,u)`$ for the counts of departing and arriving intervals. On the double hole both times must be covered by outside intervals apart from a set of probability $`o(1)`$. Either one interval covers both times or the product $`B(t,u)C(t,u)`$ is positive. The conditional expected count of intervals covering both is $`m_N-S(u)+o(1)`$, by the same single-arc estimate. Thus [the departure argument](divisor.md#3-departures-from-a-hole-in-the-core), retaining the double hole restriction on the product, gives

```math
(S(u)-(m_N-1))J_N(u)
  \le\mathbb E_t\big[\mathbf1_F(x)\mathbf1_F(x+gu)\,B(t,u)C(t,u)\big]+o(1). \tag{4}
```

Here and below the errors for single-interval means are uniform in $`u`$.

For every ordered pair of labels not counted by $`\mathcal R_{K_N}^+`$, (2) applies with $`H=K_N N`$ since both denominators exceed this bound. Thus all such pairs contribute in total at most

```math
J_N(u) S(u)^2+o(1)
```

to the right side of (4), by conditioning on $`x`$. We now show that the other pairs cost $`o_\theta(1)`$ after averaging $`u`$ uniformly over $`[h,(1+\theta)h]`$, for any $`0<h\le2/N`$ and fixed $`0<\theta<1`$.

For this last bound drop the two restrictions on $`x`$. For each ordered pair, departures and arrivals cannot occur at identical centers by nesting. At distinct centers the averaged contribution of this pair is $`O_\theta(1/N^2)`$ by [the two-time proof](../short-relations/moments.md#1-two-nearby-times). More explicitly, put $`a,b`$ equal to the larger and smaller original interval lengths, $`l=\operatorname{lcm}(v,w)`$ and $`d=\gcd(v,w)`$. If $`a\ge h`$, a nonzero signed center displacement contributing to the product has magnitude at most $`3a`$. Each is a multiple of $`1/l`$, has $`d`$ lifts and costs at most $`b`$ per lift, giving $`O(dlab)=O(N^{-2})`$. If $`a<h`$, the departing and arriving tests use entire intervals at the two times. Their averaged overlap is at most $`ab/(\theta h)`$ by integration of the overlap function, with displacements of magnitude at most $`3h`$. The same count gives $`O_\theta(N^{-2})`$, including for equal labels at different centers. There are $`o(N^2)`$ excluded ordered pairs, as needed. Consequently

```math
\mathbb E_u\!\left[\big(S(u)(1-S(u))-(m_N-1)\big)J_N(u)\right]
  \le o_\theta(1). \tag{5}
```

## 3. Comparing several times

For every fixed integer $`J\ge2`$ we claim

```math
P>1/J\quad\Longrightarrow\quad m-1\ge(J-1)/J^2. \tag{6}
```

Choose $`h>0`$ with $`S((J-1)h)=(J-1)/J`$, possible with $`(J-1)h\le2/N`$ for large $`N`$ by $`m\ge1`$. For $`1\le k<J`$ concavity gives

```math
1/J\le S(kh)\le(J-1)/J.
```

If $`m-1<(J-1)/J^2`$, choose $`\theta>0`$ sufficiently small. Then for every $`u\in[h,(1+\theta)h]`$ and all $`1\le k<J`$, the coefficient

```math
S(ku)(1-S(ku))-(m_N-1)
```

is positive by a fixed margin, since $`S(kh)\le S(ku)\le(1+\theta)S(kh)`$. Applying (5) to each interval beginning at $`kh`$ gives $`\mathbb E_u J_N(ku)=o_\theta(1)`$. But Cauchy–Schwarz on the sum of the $`J`$ indicators of $`F`$ at the translated points gives

```math
J^2 P_N^2\le J P_N+2\sum_{k=1}^{J-1}(J-k)\mathbb E_u J_N(ku).
```

This forces $`P\le1/J`$, proving (6).

Now $`P>.094>1/11`$ by (3), so (6) gives $`m-1\ge10/121`$. Substitution into (3) gives $`P>1/8`$, and hence $`m-1\ge7/64`$. This gives $`P>1/7`$ by (3) and finally $`m-1\ge6/49`$ by (6). These inequalities use only $`.4<\log(3/2)<.406`$. It follows that $`m/2\ge55/98`$, contradicting (1).
