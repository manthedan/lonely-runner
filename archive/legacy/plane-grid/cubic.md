# The sparse cube with arbitrary axis concentrations

[Main results and proof index](README.md)

[Statements](README.md) · [Reduction](cover.md) · [Mixed estimate](mixed.md)

## 1. Three kinds of triples

Use the polynomially bounded plane in [the reduction](cover.md#2-polynomial-normalization). Write $`W=S\sqcup U_0`$ for the shifted and axis parts of the sparse list, with $`|W|\le N`$ and (6) of [the reduction](cover.md#3-the-sparse-list-and-the-presentation-classes). At each center elect the least speed of $`W`$. Count its hit at radius $`1/N`$, with contribution to $`X`$ if shifted and to $`Z`$ if on the axis. Write

```math
\begin{aligned}
  x&=\lim\mathbb E X,& a&=\lim\mathbb E Z, &m&=x+a,\\
  w&=\lim 2|S|/N=x+r,& b&=\lim 2|U_0|/N=a+s.
\end{aligned}
```

Pass to subsequences throughout and use $`X,Z`$ also for the joint limiting counts. The squares are uniformly integrable by [the sparse pair theorem](../slope-colors/README.md#1-statement), since in each count the square is the sum of the count and its ordered pair count at distinct centers. We prove in the limiting law

```math
\mathbb E(X+Z)_3\le m^3+F(m,r+s),
  \qquad F(u,h)=(u+h)^3-u^3-6(u-1)_+h. \tag{10}
```

Here $`(n)_j`$ denotes a falling factorial. This is the corrected sparse estimate (6) of [the mixed setup](../mixed-subcover/setup.md#2-counts-and-conditioning).

The three bounds used are

```math
\begin{aligned}
  \mathbb E(Z)_3&\le a^3+F(a,s),\\
  \mathbb E X(Z)_2&\le x a^2,\\
  \mathbb E\big[(X)_3+3(X)_2 Z\big]
  &\le x^3+3x^2a+F(m,r)+s\big(3w^2-6(x-1)_+\big).
\end{aligned} \tag{11}
```

If either sublist has size $`o(N)`$ we may drop it. Deletion changes the count law only on an event of probability $`o(1)`$ by the raw first moment, and the means converge as before. For the shifted list alone the third bound follows from the restoration argument in §3, with the axis empty. For an axis list alone we use §2. When the axis has size $`\gg N`$ we have $`I=N^{o(1)}`$ and $`J=N^{1+o(1)}`$ as in [the mixed estimate](mixed.md#1-the-mixed-test).

## 2. At least two axis labels

For the first inequality elect internally in $`U_0`$. The resulting count dominates $`Z`$ and has the same limiting mean. Indeed [the separation argument](../axis-pairs/restoration.md#2-a-discarded-hit-against-the-presence-of-an-axis-hit) shows that axis hits lost to smaller shifted labels have expected count $`o(1)`$. For this observation only the subpower bound on the axis denominators and the shifted separation in (12) below are used. The sparse list $`U_0`$ inherits (6). Every pair of axis labels has height at most $`N^{1+o(1)}`$, so the large-pair test is empty. Apply [the localized sparse estimate (11)](../grid-blocks/scores.md#4-the-two-consequences) on this list. It gives the upper bound $`b^3-6(a-1)_+s=a^3+F(a,s)`$ for the internal limiting third factorial moment.

For the second inequality use the original masks in $`W`$. At fixed cutoff $`K`$ count ordered triples in $`S\times U_0\times U_0`$ of winning hits at three different centers, requiring $`X+Z\le K`$. Their sum is $`1_{\{X+Z\le K\}} X(Z)_2`$. Take the score measure and product of single masses of [the sparse test](../grid-blocks/scores.md#1-lists-and-measures) restricted to this product. All pair caps hold with $`K`$. The first two rectangle tests in [the localization lemma](../grid-blocks/local.md#2-three-tests-on-rectangles) hold by [the outside-position argument](../grid-blocks/scores.md#2-one-outside-position), which allows sublists with the original election. Again the large-pair test is empty. Apply the lemma, using blocks extracted on $`W`$. On each fixed block only $`o(N)`$ labels are shifted by (5) of [our grid count](cover.md#1-shifted-labels-in-a-grid). Thus the contribution from triples within that block is $`o(1)`$ by the cap and the distinct-center pair bound. The product measure there is also $`o(1)`$. Inequality (5) of the localization lemma now gives

```math
\limsup \mathbb E[1_{\{X+Z\le K\}} X(Z)_2]\le x a^2.
```

Pass to the limiting integer counts at fixed $`K`$ and increase $`K`$ to infinity.

## 3. At least two shifted labels

We show that [the restoration estimate (5)](../axis-pairs/restoration.md#1-one-plane) holds under the current assumptions. In particular we replace the condition of negligible axis mass in every short grid by (6) on $`W`$. We give the modifications including the correction from [the relative-scale argument](../relative-grid/restoration.md#3-testing-for-an-axis-hit).

Let $`Y`$ count discarded shifted hits whose own center has a shifted winner. Let $`V_0`$ count discarded axis hits whose own center has an axis winner. For $`G=gB`$ with positive generators in the normalized plane, write $`d_v=G/\gcd(G,v)`$. On the axis $`d_u=N^{o(1)}`$, $`u/G\le N^{1+o(1)}`$. When both lists are present, for some fixed $`\lambda>0`$ one of

```math
d_v\ge N^\lambda\quad(v\in S),\qquad
v/G\ge N^{1+\lambda}\quad(v\in S) \tag{12}
```

holds for the whole shifted list at each large $`N`$. In fact for $`B\ge N^{\epsilon/4}`$ clearing one row gives $`v/G=(Ai+Bj)/(Bd)`$, $`0<|i|\le N^{o(1)}`$, so $`d_v\ge B/|i|`$. For smaller $`B`$, $`A\ge N^{1+\epsilon-o(1)}`$ dominates $`|Bj|`$. This gives (12) with $`\lambda=\epsilon/8`$.

Apply [the separation and bounded test estimates (7)–(8)](../axis-pairs/restoration.md#2-a-discarded-hit-against-the-presence-of-an-axis-hit). We recall their inputs and consequences. The expected number of shifted hits sharing their center with any axis hit, and the expected number of axis hits lost to smaller shifted labels, are power-small. For instance in the first case of (12) write $`v/u=p/q`$ reduced, $`v`$ shifted and $`u`$ on the axis. Then $`q\ge N^{\lambda-o(1)}`$. A common center requires the two numerators divisible by $`p,q`$ respectively. A large divisor of a fixed polynomial label costs a power saving by its divisor bound. For $`p<N^{\lambda/3}`$ the shifted error instead has magnitude at most $`N^{-\lambda/2}`$ by the speed ratio. In the second case of (12) $`p`$ is large and the shifted label is larger. Hence $`\mathbb EY=r+o(1)`$ and $`\mathbb EV_0=s+o(1)`$.

Group the axis labels by $`d_u`$. Relax their winning masks by truncating the numerator gcd to its gcd with $`M_0`$ of the same bounded test estimate. This increases the total mean by $`o(1)`$ by the prime harmonic cutoff at polynomial height. Use events $`B_d`$ of at least one relaxed hit in group $`d`$ and $`B_{de}`$ of two relaxed hits at different centers in groups $`d<e`$. For any such event $`E`$, the estimate gives, uniformly for some fixed $`c>0`$,

```math
\mathbb E[Y1_E]=\mathbb E Y\,\Pr(E)+O(N^{-c}). \tag{13}
```

In the first case of (12) it uses invariance under shift by $`1/Q`$ with $`Q=G/\gcd(G,deM_0)`$, taking $`e=1`$ on a one-group event. All projections have orders at least $`N^{\lambda-o(1)}`$. In the second case the event has $`O(G N^{2+o(1)})`$ boundary points and shifted intervals have radius at most $`1/(G N^{2+\lambda})`$. The trimming for $`Y`$ and the variance estimates there use just polynomial height and these bounds. None of these steps assumes a bound on the size of a group.

Let $`Z_d`$ count original axis winners in group $`d`$. Since winners are at different centers,

```math
1_{\{Z>0\}}\ge \sum_d1_{\{Z_d>0\}}-\sum_{d<e}1_{B_{de}}.
```

In expectation against $`Y`$, replacing the one-group events by $`B_d`$ costs $`o(1)`$. For separate centers use the [marked pair formula](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) on the extra relaxed hits and $`Y`$. For equal centers use the power-small shifted coincidence cost times at most the subpower number of groups.

In the one-group probabilities **keep the full second-order subtraction**

```math
\Pr(B_d)\ge\mathbb E Z_d-\tfrac12\mathbb E(Z_d)_2.
```

The sum of these subtractions and $`\sum_{d<e}\Pr(B_{de})`$ is bounded by half the expected number of ordered distinct-center pairs of relaxed axis hits. This is at most $`a^2/2+o(1)`$ by the same marked pair formula. Every use of that formula here is on the full appropriate lists before taking limits, with (6) and bounded gcd masks. Thus summing (13) over the subpower many events gives

```math
\mathbb E[Y1_{\{Z>0\}}]\ge r(a-a^2/2)-o(1),\qquad
\mathbb E[Y(Z-1)_+]\le ra^2/2+o(1), \tag{14}
```

the second inequality using $`\mathbb E[YZ]=ra+o(1)`$ on separate centers. When $`U_0`$ is empty the mean assertions and (14) hold directly.

## 4. The scores and their combination

For fixed integer $`k\ge8`$ write

```math
T_k=(X)_2(X-2+3Z)\min(1,k/(X+Z-2))
```

at $`X+Z\ge3`$, zero otherwise. We have established the needed (6) of [the restoration proof](../axis-pairs/restoration.md#3-two-restoration-scores). Use its two additional scores. We detail the inputs because the raw second moment of discarded hits is not assumed bounded.

First suppose each label wins on at least a fixed positive fraction of its numerators. In addition to the triples of $`T_k`$, count ordered triples on distinct centers as follows.

* A hit from $`Y`$ and two winners, at least one shifted, have score $`\min(1,2/(X+Z-2))`$.
* A hit from $`V_0`$ and two shifted winners have score $`\min(1,2/X)`$ when $`Z\le B_0 X`$, zero otherwise, for fixed $`B_0\ge1`$.

The original and additional rules are mutually exclusive on each ordered triple, all with at least two shifted labels. Their total expected sum is at most

```math
w^3+3w^2 b+o(1). \tag{15}
```

Indeed the proof of [the two restoration scores](../axis-pairs/restoration.md#3-two-restoration-scores) uses [the raw planar comparison and zero-level argument](../rational-planes/centered.md#4-restoring-hits). Every pair has a shifted position, and the pair cuts there require no restrictions on the occupancy of axis grids. In the additional rules fixing a discarded hit and a winner has bounded load. After the discarded numerator cut the load at two winners is $`O_{k,B_0}(\lceil\exp((\log\log N)^3)\rceil)`$, since before that cut the sum over discarded centers of the largest score at the center is bounded. The discarded numerator cut has negligible cost by the bounded loads at discarded-winner pairs and (6). For the zero-level step a constant division makes these scores dominated by the ordinary restoration scores. The retention bound and the local determinant property on the remaining pairs supply the [bounded equation reduction](../dense-boxes/vector-recovery.md#3-bounded-equations-in-hit-scores), with each bounded equation negligible by sparsity. These are exactly the hypotheses for (15).

The first additional score contributes at least $`6Y(X-2+\min(Z,1))`$, and its expected lower limit is at least $`6r(m-1)_+-3ra^2`$ by (14), nonnegativity and $`\mathbb E[Y(X-1)]=rx+o(1)`$. Here subtracting one removes the winner at the discarded center. The second contributes $`6V_0(X-1)_+`$ on the indicated range. Outside it the lost expectation is at most $`6\mathbb E[V_0 Z]/B_0=O(1/B_0)`$ by counting the winner at the same center and using the distinct-center bound otherwise. Since $`\mathbb E[V_0 X]=s x+o(1)`$, the lower limit for this rule is at least $`6s(x-1)_+-O(1/B_0)`$. These pair formulas again use (6). Subtracting from (15), sending $`B_0\to\infty`$ and expanding gives

```math
\limsup\mathbb E T_k
  \le x^3+3x^2a+F(m,r)+s\big(3w^2-6(x-1)_+\big). \tag{16}
```

To remove the retention hypothesis delete labels winning on a fraction less than $`\delta>0`$ and elect again. The hypotheses for (16) persist with the original plane, even if only one list remains. Counts change only on an event of probability at most $`2\delta`$, and the two means change by $`O(\delta)`$ since new winning intervals are contained in deleted winning intervals at their own centers. The original $`T_k`$ is bounded by $`3k(X+Z)^2`$, so uniform integrability makes the cost on this event tend to zero as $`\delta\downarrow0`$. The right side of (16) is nondecreasing in the two raw means $`w\ge x,b\ge a`$ at fixed winning means. Thus we may bound it using the old raw means after applying (16) on the trimmed lists. Take limits first at fixed $`\delta`$ and then let $`\delta\downarrow0`$. Passing to the limiting count law in (16) and increasing $`k`$ gives the last inequality of (11).

Finally for $`f(u)=u^2-2(u-1)_+`$ one has $`f(x)+f(a)\le f(m)`$ since $`m=x+a\le2`$. Split a number above one into one and its excess. The sum of squares then increases upon concentrating the resulting numbers as much as possible in $`[0,1]`$. Consequently

```math
F(a,s)+s\big(3w^2-6(x-1)_+\big)
  \le F(m,r+s)-F(m,r)
```

by comparing the coefficients in $`s`$, using $`w=x+r`$. Adding the three bounds in (11) with multiplicity three on the middle one proves (10).
