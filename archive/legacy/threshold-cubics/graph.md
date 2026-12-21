# Multiplier graphs at the cubic threshold

[Main theorem](README.md#1-statement)

## 1. The graph lemma

Write $`\lesssim`$ for estimates up to $`H^{o(1)}`$ as $`H\to\infty`$, and $`\asymp_*`$ for two-sided estimates with this loss. Use the scales

```math
N=H^{3+o(1)},\quad 1\le h\le H,\quad
H^\epsilon\le L\le H,\quad
Y=Nh,\quad X=Y L,\quad K=h L^2, \tag{1}
```

where $`\epsilon>0`$ is fixed. Equivalently the comparison $`H^\epsilon\le L`$ may be assumed only for some smaller fixed exponent. Take $`\asymp_* K`$ points $`t`$ on the circle at mutual distances $`\gtrsim 1/X`$. Suppose they have the following occupancy bound. Write $`n_q(U)`$ for the number of points admitting a reduced fraction of denominator $`q`$ within distance $`U/X`$. For some fixed $`c>0`$ require

```math
\sum_{Q\le q<2Q} n_q(U)^2\ll K Q U H^{-c}
  \qquad(Q,U\ge1,\ Q U\le K H^c). \tag{2}
```

Take a collection of $`\lesssim h\ell^2`$ right bins of width comparable to $`1/Y`$ in an equal partition, where $`1\le\ell\lesssim L`$. Suppose each $`t`$ admits $`\gtrsim\ell`$ distinct positive integers $`m\asymp_*L`$ taking $`mt`$ into the given collection.

**Lemma 2.** Then $`\ell\lesssim1`$.

We call each point $`t`$ a row, and join it to the bin containing $`mt`$ by an edge labeled $`m`$. All subfamilies used below may depend on the scale and pass to subsequences.

If $`L^3/N`$ saves a fixed power, the result follows from [Joint Paths Lemma 4](../joint-large-values/paths.md#2-repeated-multiplier-choices) with first-type samples and $`P'=L`$. Suppose therefore that a counterexample exists with $`\ell`$ growing as a fixed power. After passing to subsequences fix all required size exponents to base $`H`$, so $`L\asymp_*H`$. If $`\ell\asymp_*L`$, the [lift of two multipliers](lift.md) gives a contradiction. For the rest of this chapter assume that

```math
\ell/L\le H^{-\zeta} \tag{3}
```

for a fixed $`\zeta>0`$.

Keep just $`\asymp_*\ell`$ edges per row. The next nonconcentration fact applies also after any further restriction retaining $`\gtrsim K\ell`$ edges. For a bin with center $`y`$ use the integer branch of an edge given by

```math
mt-y=J+O(1/Y)
```

with representatives in $`[0,1)`$.

## 2. No large common feature

No restriction retaining $`\gtrsim K\ell`$ edges can have either of the following properties for even one fixed $`\rho>0`$.

* Each row in use has a divisor $`d\ge H^\rho`$ of all its remaining labels.
* Each bin in use has a divisor $`d\ge H^\rho`$ of all its remaining labels, and the remaining branches there agree modulo $`d`$.

In fact apply [the two double steps argument](../odd-lifts/paths.md#3-label-factors-and-two-double-steps), using the bin-count parameter $`E=1`$ there. We only use that argument through (10). The input graph on $`\gtrsim K`$ rows with degrees $`\gtrsim\ell`$ is obtained directly by dropping rows below a sufficiently small subpower times $`\ell`$ and rounding down to a common degree.

The [feature selection](../square-root-grid/paths.md#5-a-repeated-small-graph) used there chooses features of largest possible divisor at a frequency threshold. Any divisor in the two properties above meets every threshold at its vertex when the vertex has sufficient degree. This persists on the dyadic degree band, since all incidences at that vertex have the feature. Thus with $`R,B`$ the adjusted row divisor and bin divisor scales in the cited two-step argument we have $`RB\gtrsim H^\rho`$. Indeed $`RB`$ bounds each of the two chosen divisors up to subpowers.

But (10) there gives

```math
L^3\gtrsim N R^3 B^4,
```

which is impossible. To check this use independently of the hypothesis of their Lemma 2, the only inputs up to (10) are (1), (2), the indicated degrees, output bin bound and $`\ell`$ growing by a positive power. In detail with $`S_0=L/(RB)\gtrsim\sqrt\ell`$, if $`S_0\lesssim\sqrt h`$ use the variable number of double steps in [Joint Paths §3](../joint-large-values/paths.md#3-choosing-the-path-length) after (13) there. It yields a contradiction using just $`N\ge H^{5/2+\epsilon'}`$ for a sufficiently small fixed $`\epsilon'>0`$. Otherwise for two double steps the endpoint ratios are $`h/S_0^2,L^3/(NR^3 B^4),L^3/(N h R^3 B^4)`$. The first saves a power, so the second cannot do so.

For either side of the graph the sum over its vertices of the maximum frequencies of the respective features with divisor $`\ge H^\rho`$ is therefore smaller than $`K\ell`$ by a fixed power, for each fixed $`\rho>0`$. Otherwise retain just edges having one maximizing feature per vertex at this side, a contradiction.

## 3. Three edges

Use a family of $`\gtrsim K\ell`$ edges on which all remaining rows have degree $`\asymp_*\ell`$ and all remaining bins have degree $`\asymp_* Z`$ with $`Z\gtrsim L^2/\ell`$. To obtain it take a dyadic bin degree band carrying $`\gtrsim K\ell`$ edges and use $`Z`$ for that scale. There are $`\lesssim K\ell/Z`$ bins in the band, and $`Z\gtrsim L^2/\ell`$ follows from the original bin count. Prune vertices falling below a sufficiently small subpower times their respective degree scales, charging each deleted edge at the first deletion of one of its endpoints. This leaves at least half the edges of the band.

Take paths

```math
t\xrightarrow{a}y_1\xleftarrow{b}t_1
\xrightarrow{c_1} y
```

with respective integer branches $`I,J,J_1`$. There are $`\asymp_* K\ell^2 Z`$ paths. We may impose

```math
(a,b,I-J)\lesssim1,\qquad (b,c_1)\lesssim1, \tag{4}
```

where parentheses denote gcd. Indeed for the first gcd exceeding $`H^\rho`$, at each first edge the second edges with this property have one of subpower many bin features from divisors of $`a`$ with the specified residue of $`I`$. Thus their path count is bounded up to subpowers by $`Z\ell`$ times the sum of the maximum bin frequencies in §2. For the second gcd use divisors of $`b`$ at the middle row, bounding the cost by $`Z\ell`$ times the analogous sum of maximum row frequencies. Both costs save powers for every fixed $`\rho>0`$, so choose $`\rho`$ tending to zero sufficiently slowly.

By [the three-edge calculation](../odd-lifts/paths.md#4-three-edges), here with the original labels, each path gives an endpoint record

```math
\begin{gathered}
(t,y,u,v,w),\qquad (u,v,w)=(a c_1,b,c_1(I-J)+b J_1),\\
|u t-v y-w|\lesssim L^2/X,\qquad
u\asymp_* L^2,\quad v\asymp_* L,\quad \gcd(u,v,w)\lesssim1.
\end{gathered} \tag{5}
```

The gcd bound follows from (4). A record has only subpower multiplicity. Indeed factor $`u`$ and use the prescribed $`v`$. The interior row obeys $`\|b t_1-a t\|,\|c_1 t_1-y\|\lesssim1/Y`$. Subtracting any one solution and cross multiplying gives exact proportionality of the nearest integers since $`L/Y=o(1)`$ with room for subpowers. By (4) the row is specified up to subpower possibilities at spacing $`\gtrsim1/X`$. The first edge fixes $`y_1`$.

Use $`K'=h\ell^2`$ for the bin bound. At each endpoint pair take all integer triples satisfying the upper bounds in (5), allowing signs and omitting the gcd cut. Fix common subpower factors large enough throughout this construction. As in [the endpoint ranks](../odd-lifts/paths.md#5-the-endpoint-ranks), rank at most one gives subpower records per pair by (5), while rank three gives $`\lesssim L^5/X`$ by triangulation. Relative to $`K \ell^2 Z\gtrsim K\ell L^2`$ the resulting totals have ratios at most

```math
\lesssim h\ell/L^2,\qquad
  \lesssim \ell L^2/N
```

respectively. Both save a power by (3).

## 4. Exact rational centers at both ends

Thus $`\gtrsim K\ell^2 Z`$ paths occur at endpoint pairs of rank two. Keep a dyadic band of the number of triples in the symmetric region at each such pair with common scale $`g`$, retaining this same lower bound. Put

```math
W=L^3/g.
```

There must be $`\gtrsim K\ell^2 Z W/L^3\gtrsim\sqrt{K K'}\,W`$ different endpoint pairs. In particular $`W\lesssim\sqrt{K K'}=hL\ell`$ and

```math
\frac{\sqrt{K K'}\, W^2}{X Y}
  \lesssim \frac{h L^2\ell^3}{N^2}
  \le H^{-3\zeta+o(1)}. \tag{6}
```

We record a precise rational description of the common plane at each endpoint pair. Projection of the plane to the $`u,v`$ coordinates has rank two. Indeed any proportionality between these coordinates in two triples with nonzero $`v`$ would extend to the last coordinate by cross multiplication, since $`L^3/X=o(1)`$ with room for subpowers. The same comparison with any actual record works if one of the projected vectors vanishes. Consequently there are rationals $`t^\circ,y^\circ`$ such that **all** the triples in this plane satisfy

```math
u t^\circ-v y^\circ=w.
```

Let $`q,r`$ be the respective reduced denominators and $`e=\operatorname{lcm}(q,r)`$. Then

```math
e\lesssim W,\qquad
|t-t^\circ|\lesssim W/(e X),\qquad
|y-y^\circ|\lesssim W/(e Y). \tag{7}
```

Indeed work in coordinates $`u,v,u t-v y-w`$ divided respectively by $`L^2,L,L^2/X`$. The planar section has subpower area. Triangulating with all lattice points as vertices gives a nondegenerate triangle of area $`\lesssim1/g`$. Its two edge differences have a nonzero integer determinant in the original first two coordinates of absolute value $`\Delta\lesssim L^3/g=W`$. Cramer's rule shows $`e\mid\Delta`$. The other two minors give

```math
\Delta|t-t^\circ|\lesssim L^3/(g X),\qquad
\Delta|y-y^\circ|\lesssim L^4/(g X),
```

which proves (7). This also gives $`W\gtrsim1`$, so we may enlarge it to at least one at subpower cost.

Take common dyadic sizes $`e\asymp E,\ q\asymp Q,\ r\asymp Q'`$ on $`\gtrsim K\ell^2 Z`$ paths. Set

```math
U=\max(1,W/E),\quad B=E/Q,\quad A=E/Q'.
```

Here $`B,A`$ are unrelated to the feature scales of §2. They are at least one for dyadic lower ends. For each $`e`$ choose one pair $`(q,r)`$ retaining $`\gtrsim K\ell^2 Z`$ paths in total, possible by the divisor bound. Use incidence counts

```math
m_q=n_q(U_*),\qquad
n'_r=\#\{ y:\|y-a/r\|\le U_*/Y
\text{ for some }(a,r)=1\},
```

with $`U_*\asymp_* U`$ large enough for (7), and all original rows and bins. Use the bin collection in §1, with size $`\lesssim K'`$.

Keep common dyadic bands $`m_q\asymp m,\ n'_r\asymp n`$ retaining $`\gtrsim K\ell^2 Z`$ paths. Write $`D`$ for the number of $`e`$ in use. By the endpoint pair count and (2) we have

```math
D m n\gtrsim\sqrt{K K'}\, W,\qquad
D m^2\lesssim K W H^{-c}. \tag{8}
```

Indeed each $`q`$ repeats at most $`O(B)`$ times, with $`Q U_*\lesssim W/B\lesssim K`$, and $`W\lesssim K`$ keeps the full range within (2). In particular $`D n^2\gtrsim K' W H^c`$. The number $`D_2`$ of distinct $`r`$ satisfies $`D_2\gg D/A`$, and $`n\lesssim Q'U_*\lesssim W/A`$ by spacing. Thus

```math
D_2 n\gtrsim K' H^c. \tag{9}
```

Take the number $`D_1`$ of distinct $`q`$. If $`D_1m/K`$ grows by a fixed power, apply the [mixed incidence bound](mixed.md#1-statement) with $`K,K'`$ and $`X,Y`$ as here, incidence scales $`Q,Q'`$ and offsets $`U_*,U_*`$. The multiplicities of the two denominator maps are $`O(B),O(A)`$, compensating the decreases in $`Q U_*,Q'U_*`$ relative to $`W`$. By (6), (8) and (9) all conditions hold, giving a contradiction.

## 5. Replacing the first row

Otherwise, after passing to a subsequence,

```math
D_1 m\lesssim K,\qquad Dm\lesssim K B. \tag{10}
```

With $`\gtrsim K\ell^2 Z`$ paths still available we may suppose each starting row is incident with only subpower many of these $`q`$, using the counts $`m_q`$. Indeed any starting row gives at most $`\lesssim\ell^2 Z`$ paths and the sum of incidence counts is $`\lesssim K`$ by (10). Choose a sufficiently large subpower cutoff so the rows above it supply less than half the paths in use. We may also require

```math
(a,q)\lesssim1. \tag{11}
```

For any fixed $`\rho>0`$ the first edges violating $`(a,q)\le H^\rho`$ have one of subpower many large divisors per starting row, by the divisor bound on the allowed $`q`$. Thus the sum bound of §2 saves a fixed power in their count relative to $`K\ell`$, and each such edge supplies at most $`\lesssim Z\ell`$ paths. Send $`\rho`$ to zero sufficiently slowly.

The interior row $`t_1`$ of each remaining path has a rational approximation

```math
t_1^\circ=(a t^\circ-I+J)/b
  =(y^\circ+J_1)/c_1,
  \qquad |t_1-t_1^\circ|\lesssim U/X. \tag{12}
```

The equality holds **exactly** by (5) on the common rational plane, and the error follows from either expression by (7) and the branch errors. If $`s`$ is the reduced denominator of $`t_1^\circ`$, then

```math
q\mid a s,\quad r\mid s,\qquad
s\mid bq,\quad s\mid c_1 r.
```

In particular

```math
e/(e,s)\mid(a,q),\qquad s/(e,s)\mid(b,c_1),\qquad e/q\mid b.
\tag{13}
```

By (4) and (11) each of $`e,s`$ allows just subpower many choices for the other, and $`s\asymp_* E`$.

Keep one $`s`$ per $`e`$ and a dyadic band of $`s`$ values, then a common dyadic band with count $`m'`$ up to constant factors of rows admitting a reduced fraction of denominator $`s`$ within $`U_{**}/X`$, with $`U_{**}\asymp_* U`$ large enough for (12). These choices retain $`\gtrsim K\ell^2 Z`$ paths. Write $`D'`$ for the remaining number of $`e`$. We claim

```math
D'm'\gtrsim K\max(B,L/\ell). \tag{14}
```

Fix $`e`$ and a possible middle row $`t_1`$. Its $`t_1^\circ`$ is unique since $`s U_{**}/X\lesssim W/X`$ saves a power. By (13) there are $`\lesssim\min(\ell,L/B)`$ choices for $`b`$ at this row. The bin $`y_1`$ and the branch $`J`$ are then fixed. There are $`\lesssim\ell`$ choices for the last edge.

For the first edge, each $`a\asymp_* L`$ allows at most $`(a,q)\lesssim1`$ choices of $`t^\circ`$ modulo one, since

```math
a t^\circ\equiv b t_1^\circ\bmod1.
```

There are at most a bounded number of lifts of $`t^\circ`$ by (7) and $`0\le t<1`$. Each fixes $`I`$ by (12). The actual first edge imposes $`a t=y_1+I+O(1/Y)`$, leaving subpower many choices for $`t`$ by spacing. Thus $`\lesssim L`$ first edges suffice, with no factor $`U`$ for the width of the rational approximation.

Consequently

```math
K\ell^2 Z\lesssim D'm'\min(\ell,L/B)\ell L.
```

Using $`Z\gtrsim L^2/\ell`$ yields (14).

By (10) and (14) we have $`D'm'\gtrsim Dm`$, so

```math
D'm'n\gtrsim\sqrt{K K'}\,W.
```

Again (2) gives $`D'(m')^2\lesssim K W H^{-c}`$ since the denominators $`s`$ repeat at most subpower times. The analogue of (9) follows as before, using the right counts still of size $`n`$ and multiplicity at most $`O(A)`$ even on this restriction. The number of distinct $`s`$ times $`m'`$ is $`\gtrsim K L/\ell`$ by (14), exceeding $`K`$ by a power. The [mixed incidence bound](mixed.md#1-statement) applied with denominator pairs $`(s,r)`$ now contradicts (6). This proves Lemma 2.
