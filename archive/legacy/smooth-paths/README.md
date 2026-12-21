# Paths through intermediate factors of smooth multipliers

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We give an incidence bound for circle samples and their integer multiples. When the multipliers have small prime factors throughout, the path construction can repeat only one intermediate factor. This avoids the need for a full product of multiplier ranges to land in a specified interval of exponents.

## 1. Statement

Use $`H\to\infty`$ and $`\lesssim`$ to allow factors $`H^{o(1)}`$, with $`\gtrsim,\asymp_*`$ interpreted correspondingly. Suppose for fixed $`C>1`$ and $`0<\epsilon<1`$ that

```math
1\le K,X,M\le H^C,\qquad K^3/X^2\le H^{-\epsilon},
  \qquad M\lesssim\sqrt K. \tag{1}
```

Use a set $`\mathcal T`$ of $`\asymp_* K`$ points on the circle spaced by $`\gtrsim 1/X`$. For each positive integer $`e`$ set

```math
b_e(P)=\#\{t\in\mathcal T:\|e t\|\le P/X\}.
```

Here $`\|\,\cdot\,\|`$ denotes distance to an integer. Suppose for fixed $`c>0`$ we have

```math
\sum_{e\le P} b_e(P)^2\ll K P H^{-c}
  \qquad (1\le P\le K H^c). \tag{2}
```

This is the common denominator estimate used in [Joint Paths §§1–2](../joint-large-values/paths.md#1-separated-samples-and-occupancy), in its form after summing over divisors.

Let $`\mathcal B`$ consist of $`\lesssim K\ell^2/M^2`$ intervals of length $`\lesssim M/X`$ on the circle, for some $`1\le\ell\lesssim M`$. For every $`t\in\mathcal T`$ suppose there are $`\gtrsim\ell`$ distinct integers $`m\asymp_* M`$, $`m>0`$, with

```math
m t\in\bigcup\mathcal B.
```

**Theorem 1.** If all these integers have no prime factor above $`H^{\epsilon/200}`$, then $`\ell\lesssim1`$.

The conclusion means that no sequence of such incidences can have $`\ell`$ growing by a fixed positive power, even with subpower losses in the hypotheses as indicated. The proof uses (2) only at the original samples. We also give a [Fourier consequence](fourier.md).

## 2. Choosing one factor to repeat

Suppose $`\ell`$ grows by a fixed positive power on a subsequence. Keep the same number $`\asymp_*\ell`$ of distinct choices per sample. Write each chosen multiplier as a product $`m_1\cdots m_k`$ of a bounded number of positive factors of size at most $`H^{\epsilon/100}`$. For example, collect prime factors until the product first exceeds $`H^{\epsilon/200}`$, start a new group and keep a possible smaller final factor. The number of groups is bounded in terms of $`C,\epsilon`$. Choose one factorization per record. Use a common $`k`$ and common dyadic ranges $`m_i\asymp D_i`$ on a family of $`\gtrsim K\ell`$ records. Write $`G_i=D_1\cdots D_i`$, $`G_0=1`$.

Build layers of vertices. The first, layer zero, consists of the original samples. At layer $`i>0`$ use a partition of the circle into cells of equal length comparable to $`G_i/X`$. A record gives a path through the cells containing $`m_i\cdots m_1 t`$, with edges labeled by the factors $`m_i`$.

Edges are distinguished by their two vertices and their label. Their endpoint representatives $`x,y`$ satisfy

```math
m_i x-y=J+O(G_i/X)
```

for an integer $`J`$, using real representatives in $`[0,1)`$. At a given $`x`$ there are $`\lesssim1`$ choices for $`y`$ once the label is known. Given $`y`$, label and $`J`$, there are $`\lesssim1`$ choices of $`x`$. Thus forward and reverse degrees are at most $`\lesssim D_i,\lesssim D_i^2`$ respectively. The terminal layer in use has $`\lesssim K\ell^2/M^2`$ vertices by the interval bound.

Pass to subgraphs so at every edge layer $`i`$ forward and reverse degrees at all remaining vertices are respectively $`\asymp_* L_i,\asymp_* U_i`$, preserving $`\gtrsim K\ell`$ paths. To see this, use the initial numbers of paths through each vertex and edge. Choose dyadic ranges about $`n_i`$ for the vertex counts at each layer $`0\le i\le k`$, and about $`w_i`$ for edge counts at each layer $`1\le i\le k`$, retaining $`\gtrsim K\ell`$ paths. Use the graphs of their edges with $`L_i=n_{i-1}/w_i`$, $`U_i=n_i/w_i`$. These give the required upper bounds. Delete any vertex failing a corresponding lower bound divided by a sufficiently large subpower, together with all its edges. At each deletion charge paths still present, counting at most $`2w_i`$ per edge on the failing side. Since there were $`\lesssim K\ell/n_j`$ relevant vertices at layer $`j`$, the charges total less than half the retained count.

There are $`\asymp_* K`$ remaining original samples by the bound on the initial number of paths per sample. Counting paths from the two ends gives

```math
\prod_i L_i\gtrsim\ell,\qquad
\prod_i U_i\gtrsim M^2/\ell.
```

We may now concatenate retained edges freely, using the approximate relations above.

Pass to limits of all size exponents to base $`H`$. Choose a layer $`j`$ at which $`L_j`$ has positive exponent, and both

```math
L_j U_j\gtrsim D_j^2,\qquad
\prod_{i\le j} L_i U_i\gtrsim G_j^2 \tag{3}
```

hold. Indeed at a layer where $`L_i`$ has exponent zero, $`L_i U_i/D_i^2`$ has nonpositive exponent. If any cumulative product of these ratios has positive exponent, take the first layer attaining the maximal cumulative exponent. Otherwise the final cumulative exponent is zero, and the last layer with $`L_j`$ of positive exponent works since every later increment is nonpositive.

Use abbreviations

```math
G=G_j,\quad D=D_j,\quad L=L_j,\quad U=U_j,\qquad
A=\prod_{i\le j} L_i,\quad B=\prod_{i\le j} U_i.
```

Name the vertices at layers $`0,j-1,j`$ respectively $`t,z,y`$, with separate copies of the first two roles even if $`j=1`$. Use every path through layer $`j`$ as a direct edge from $`t`$ to $`y`$ with multiplier $`m=u r`$, where $`u`$ is the product up to layer $`j-1`$ and $`r`$ is the last label. Thus

```math
\begin{aligned}
  u t-z&=I+O(G/(D X)),\\
  r z-y&=J+O(G/X),\\
  m t-y&=I_m+O(G/X),\qquad I_m=r I+J.
\end{aligned} \tag{4}
```

Each direct edge remembers its entire path. The integers in (4) are unique at large $`H`$, and $`u=1`$, $`I=0`$ for $`j=1`$. The direct graph has forward and reverse degrees $`\asymp_*A,\asymp_* B`$ and $`\asymp_* KA`$ edges. Each last edge from $`z`$ to $`y`$ occurs on $`\asymp_* B/U`$ direct edges. At fixed $`t,m`$ there are at most subpower many direct edges by factoring $`m`$ and using the single-layer bound at each step.

## 3. Frequent divisors and common copies

We use the threshold argument from [Paths §5](../square-root-grid/paths.md#5-a-repeated-small-graph). The two graphs here have the **same** right vertices. The integer branch of a direct edge must be compatible with the branch of its last edge, even when the frequent divisors are large.

On each direct edge choose features of the following kinds, with their frequencies measured in the indicated graphs **before** making any further deletions.

* At $`t`$, any divisor of $`m`$, with frequency among its $`A`$-scale direct edges.
* At $`z`$, any divisor of $`r`$, with frequency among its $`L`$-scale last edges.
* At $`y`$, any pair consisting of a divisor $`F_y`$ of $`m`$ and the residue of $`I_m`$ modulo $`F_y`$, with frequency among its $`B`$-scale direct edges.

At each threshold $`\sigma`$ use a feature of largest divisor whose frequency is at least $`H^{-\sigma}`$ times the respective scale $`A,L,B`$. Break ties consistently, using only the last edge as input at $`z`$.

Take $`\xi\downarrow0`$ sufficiently slowly, let $`m_0=\lceil 20(C+1)/\xi\rceil`$ and use thresholds

```math
\sigma_{i+1}=1000\sigma_i,\quad 1\le i\le m_0,\qquad
\sigma_{m_0+1}=\xi^2.
```

Require the original losses and all divisor counts at any fixed polynomial size to be $`H^{o(\sigma_1)}`$, also for $`m_0`$ and logarithmic factors. This is possible by diagonal selection. Divisor one is always available. On each direct edge there exists a threshold $`\sigma=\sigma_i`$, $`i\le m_0`$, at which none of the three divisors increases by a factor $`>H^\xi`$ at the next threshold, since they increase monotonically and are at most $`H^{C+o(1)}`$. Fix one such $`\sigma`$ on a family of size at least the original direct count divided by $`m_0`$.

Use $`r_t,r_z`$ for the two chosen row divisors and $`(F_y,j_y)`$ for the chosen feature at $`y`$, with $`0\le j_y<F_y`$. These symbols refer to the individual edge choices until vertices are copied. At each original vertex there are $`\le H^{\sigma+o(\sigma_1)}`$ possible chosen features by counting incidences with divisors.

Write

```math
f=(F_y,r),\qquad g=F_y/f.
```

By (4), $`g\mid u`$ and $`I`$ has one required residue $`j_z`$ modulo $`g`$ determined by $`r,J,F_y,j_y`$. Indeed $`f\mid J-j_y`$ and $`(r/f,g)=1`$. Take $`0\le j_z<g`$. Set

```math
R_t=r_t/(r_t,F_y),\qquad R_z=r_z/(r_z,f).
```

For each last edge with its choice $`(F_y,j_y)`$ remove all associated direct edges if their number is below $`(B/U)H^{-3\sigma}`$. This costs at most $`KA H^{-2\sigma+o(\sigma_1)}`$ since there are $`\asymp_* KA U/B`$ last edges before copying. At a given $`z`$ every surviving pair $`(g,j_z)`$ occurs on at least this many incoming paths in (4). Each incoming path gives subpower many possibilities by $`g\mid u`$. Hence there are at most $`H^{3\sigma+o(\sigma_1)}`$ such pairs.

Copy vertices according to

```math
(r_t,R_t)\quad\text{at }t,\qquad
(r_z,R_z,g,j_z)\quad\text{at }z,\qquad
(F_y,j_y)\quad\text{at }y.
```

Each original vertex has at most $`H^{4\sigma+o(\sigma_1)}`$ copies and each original last edge has at most $`H^{\sigma+o(\sigma_1)}`$ copies, determined by the $`y`$ choice. Each direct edge is used just once. Retain a common dyadic band of each of $`R_t,R_z,F_y,f`$ with respective scales $`R_0,R,F,f_0`$ on a family of $`KA H^{-o(\sigma_1)}`$ direct edges. In particular $`g\asymp F/f_0`$.

Continue to prune by any of these rules, deleting every associated direct edge.

* Delete a copied last edge with fewer than $`(B/U)H^{-12\sigma}`$ direct edges.
* Delete a $`t`$ or $`y`$ copy of direct degree below $`A H^{-12\sigma}`$ or $`B H^{-12\sigma}`$ respectively.
* Delete a $`z`$ or $`y`$ copy of last-edge degree below $`L H^{-12\sigma}`$ or $`U H^{-12\sigma}`$ respectively.

Retain only edges used by remaining paths. This costs at most $`KA H^{-8\sigma+o(\sigma_1)}`$ by the copy bounds and original vertex counts $`\lesssim K,KA/B,KA U/(B L)`$ at $`t,y,z`$ respectively, using the stated $`o(\sigma_1)`$ losses. For the last rule, one last edge costs at most the original incoming path count at $`z`$. Thus $`\gtrsim KA`$ direct edges survive.

## 4. A common normalization

Use row and bin variables

```math
\tau_t=R_t t,\qquad \tau_z=R_z(z+j_z)/g,\qquad
\sigma_y=(y+j_y)/F_y.
```

For the direct and last edges the normalized labels and branches are respectively

```math
\begin{array}{ll}
  d=m/(F_y R_t), & J'=(I_m-j_y)/F_y,\\
  d=r/(f R_z),   & J'=(J+rj_z-j_y)/F_y.
\end{array}
```

All these numbers are integers. In both graphs,

```math
d\tau-\sigma_y=J'+O(G/(F X)).
```

The branches satisfy on every direct edge

```math
J'_{\mathrm{direct}}=J'_{\mathrm{last}}
  +(r/f)(I-j_z)/g. \tag{5}
```

Use label scales

```math
T=G/(F R_0),\qquad S=D/(f_0 R)
```

in the direct and last graph, respectively.

By the original degree bounds at fixed row and label,

```math
R\lesssim D/L.
```

At fixed $`y`$ copy, $`f\mid F_y`$ has subpower many choices. Every such $`f`$ divides $`r`$ and imposes $`J\equiv j_y\bmod f`$. Since $`|J|\ll D`$, the number of last edges at that copy is at most $`\lesssim D^2/f_0^2`$ by spacing.

Consequently

```math
f_0\lesssim D/\sqrt U\lesssim \sqrt L,\qquad
H^{\epsilon/100}\gtrsim S\gtrsim\sqrt L.
```

In particular $`S`$ grows by a fixed power.

We have the following two bounds in each normalized graph at every copy.

1. At a row any fixed divisor $`h>H^\xi`$ divides the new label on fewer than $`H^{-900\sigma}`$ times the forward degree scale of edges.
2. At a bin $`y`$ the same bound holds with the reverse degree scale for $`h\mid d`$ together with a fixed $`J'\bmod h`$.

For the first assertion in the direct graph, $`r_t h`$ would divide the original label, contradicting the choice of threshold if its original frequency reached $`A H^{-1000\sigma}`$. In the last graph use $`r_z h`$ and $`L`$, allowing $`H^{\sigma+o(\sigma_1)}`$ copies per last edge. For the second assertion in the direct graph the original feature would be $`F_y h`$ with a fixed residue of $`I_m`$ modulo that divisor. In the last graph use (5), since $`h\mid r/f`$ makes the direct branch congruent to the last branch. Each last edge now supplies at least $`(B/U)H^{-12\sigma}`$ direct edges, with no repetitions, so a violation would again produce an original feature at the next threshold. This proves both assertions.

## 5. Repeating the intermediate factor

Choose a fixed integer $`n\ge1`$, after subselection, such that

```math
\sqrt K H^{\epsilon/50}\le D_*:=(G/F) S^n
  \le\sqrt K H^{\epsilon/20}. \tag{6}
```

This is possible by $`G/F\lesssim M\lesssim\sqrt K`$ and §4's bounds on $`S`$.

Start at a $`t`$ copy, take one direct edge to a $`y`$ copy, then $`n`$ double steps from $`y`$ to $`z`$ and back to $`y`$ using the last graph, and finish along a direct edge in reverse to a $`t`$ copy. We group the edges instead into $`n+1`$ row-to-row steps, each via a $`y`$ copy. Use $`a,b`$ for the normalized forward and reverse labels in one row-to-row step, $`J',J''`$ for the branches. Thus

```math
a\tau_{\mathrm{old}}-b\tau_{\mathrm{new}}=J'-J''+O(G/(F X)).
```

Let $`A_0=B_0=1,C_0=0`$ and recursively use

```math
A_i=a A_{i-1},\qquad B_i=b B_{i-1},\qquad
C_i=a C_{i-1}+B_{i-1}(J'-J'').
```

Retain at least half the choices of each individual edge while requiring

```math
(a,B_{i-1})\lesssim1,\qquad
(A_i,B_i,C_i)\lesssim1. \tag{7}
```

This follows from [the repeated path exclusions](../square-root-grid/paths.md#6-repetition-and-recovery) since §4 supplies the two frequency bounds in both graphs. We give the details.

Exclude forward edges with $`(a,B_{i-1})>H^\xi`$. For every divisor $`h`$ of $`A_i`$ with $`h_1=h/(h,B_{i-1})>H^\xi`$ exclude reverse edges with

```math
h\mid b,\qquad C_i\equiv0\bmod h.
```

This imposes at most one residue class for $`J''`$ modulo $`h_1`$. The two exclusions cost a vanishing fraction by the frequency bounds and the divisor bound since every degree is at least $`H^{-12\sigma}`$ times its scale. The products are of fixed polynomial size. To see (7), $`g_0=(A_i,B_{i-1},C_i)`$ is at most $`(a,B_{i-1})(A_{i-1},B_{i-1},C_{i-1})`$. Now $`h=(A_i,B_i,C_i)/g_0`$ divides $`b`$ and satisfies $`(h,B_{i-1})\mid g_0`$. By the reverse exclusions $`h\le H^\xi g_0`$, proving the claim by induction.

There are $`\gtrsim K`$ starting copies and thus at least

```math
\gtrsim K A B (L U)^n\gtrsim K G^2 D^{2n} \tag{8}
```

such paths. Record only the first and last row copies and $`A_{n+1},B_{n+1},C_{n+1}`$. With $`t,t'`$ the endpoints we have

```math
|A_{n+1} R_t t-B_{n+1} R_{t'}t'-C_{n+1}|\lesssim D_*/X,\qquad
A_{n+1},B_{n+1}\asymp_* D_*/R_0. \tag{9}
```

Indeed the first step uses scales $`T,S`$, every intervening step $`S,S`$, and the final one $`S,T`$. Each error in the displayed linear combination has a multiplier comparable to $`S^n`$.

## 6. Recovering the paths

Each fixed record determines all normalized labels up to subpower choices by the divisor bound. Consider the $`i`$th interior row, $`1\le i\le n`$. The prefix and suffix equations constrain its $`\tau_z`$ modulo one with coefficients

```math
B_i\asymp S^i,\qquad A_{n+1}/A_i\asymp S^{n+1-i}
```

and errors $`\lesssim S^{i-1}G/(F X)`$ and $`\lesssim S^{n-i}G/(F X)`$ respectively. Indeed the prefix ends at a $`z`$ and the suffix starts there, so the internal multipliers only are used on their errors. The two coefficients have gcd $`\lesssim1`$ by (7). Subtract any one possibility and cross multiply the resulting two approximations. The error is $`\lesssim D_*/X=o(1)`$, so the two nearest integers are exactly proportional. Thus $`\tau_z`$ lies modulo one in subpower many arcs of length

```math
\lesssim G/(S F X).
```

Given the preceding $`y`$ copy there are $`\lesssim R^2`$ possible copies of the interior row. To see this, take at most $`O(R)`$ choices for $`R_z`$ and recover in path order. Initially guess $`F_y`$ in $`O(F)`$ ways. This determines $`m=F_y R_t a`$ at the first step, hence the bin and edge to subpower multiplicity by §2, and also the copy. Whenever the preceding $`y`$ copy is known, $`g\mid F_y`$ has subpower many choices, fixing $`f`$ on the reverse edge. With $`R_z`$ also fixed the condition on $`\tau_z=R_z(z+j_z)/g`$ puts $`z`$ modulo one in $`O(R)`$ arcs per possible arc for $`\tau_z`$, of length

```math
\lesssim \frac{g G}{R_z S F X}
\asymp_* \frac G{D X}.
```

In fact $`(z+j_z)/g`$ lies in $`[0,1)`$, so it suffices to invert multiplication by $`R_z`$ before multiplying by $`g`$. Spacing and the copy count now give the stated bound. The reverse label $`r`$ is fixed by $`f,R_z,b`$.

From an interior row copy guess the outgoing $`f`$ in $`O(f_0)`$ ways. This gives the next $`r`$, hence the next bin and copy up to subpowers. Iterate to the final bin, where the final direct edge has its original label $`m`$ determined by $`F_y,R_{t'},b`$. All additional choices cost subpowers. This proves an upper bound $`\lesssim R^{2n} F f_0^n`$ for the multiplicity of a record.

By (8) the number of distinct records is therefore at least

```math
\gtrsim K G^2 D^{2n}/(R^{2n} F f_0^n)
  = K D_*^2 F f_0^n\ge K D_*^2. \tag{10}
```

## 7. Endpoints

Use the [endpoint count](../square-root-grid/paths.md#2-the-endpoint-bound) on (9), with its parameters $`D,R`$ replaced by $`D_*,R_0`$. Here $`K/D_*^2`$, $`K D_*/X`$ and $`D_*^2/X`$ all save powers by (1) and (6). We recall the argument to give the precise use of (2).

At fixed endpoint copies take all integer triples $`(a,b,m)`$ with the bounds

```math
|a|,|b|\lesssim D_*/R_0,\qquad
|a R_t t-b R_{t'}t'-m|\lesssim D_*/X,
```

fixing the subpower factors large enough to include (9). Rank at most one costs at most subpower records per pair by (7). At rank three triangulation after the indicated linear change and rescaling gives $`\lesssim D_*^3/(R_0^2 X)`$ lattice points per pair. Both totals are negligible compared to (10).

At rank two project to the first two coordinates. These have rank two since a proportional pair gives proportional last coordinates by cross multiplication and $`D_*^2/X`$ saving a power. Choose a common dyadic range with $`\asymp w`$ lattice points, accounting for $`\gtrsim K D_*^2`$ records. Put

```math
P=D_*^2/(R_0 w).
```

There must be $`\gtrsim K R_0 P`$ endpoint pairs and therefore $`R_0 P\lesssim K`$. As in the cited count, triangulate the rescaled planar section with all lattice points. Some triangle has area $`\lesssim1/w`$. Pull its two edge differences back to the original coordinates. The first two coordinates give a nonzero determinant of magnitude $`\Delta`$, and the three minor bounds yield

```math
1\le\Delta\lesssim P/R_0,\qquad
\|\Delta R_t t\|,\ \|\Delta R_{t'}t'\|\lesssim P/X.
```

Taking $`P'\asymp_*P`$ sufficiently large, the count of endpoint pairs is bounded by

```math
\lesssim\sum_{\Delta\lesssim P/R_0}
  \left(\sum_{r\asymp R_0} b_{\Delta r}(P')\right)^2
  \lesssim R_0\sum_{e\le P'}b_e(P')^2
  \lesssim R_0 K P H^{-c}
```

by Cauchy, the divisor bound and (2). This is impossible, proving Theorem 1.

## 8. Checks

Run Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) checks 2,389 prefix choices, 16,688 pairs of branch normalizations and 32,400 two-step records. For [the recursive projection](fourier.md#3-a-recursive-obstruction) it tests 5,355 lifted angles, 16,617 individual hits, 12,211 distinct-center pairs and 64,260 signed multiplier identities. The pairs include 112 cases with multiple lifts at fixed divisor. These tests concern finite identities and leave the estimates to independent review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
