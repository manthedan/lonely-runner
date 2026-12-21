# Three successive multiplier edges

[Main theorem](README.md#1-statement)

## 1. Data

Use $`Y=N h`$, $`X=Y L`$, $`K=h L^2`$, and the ranges of [Theorem 1](README.md#1-statement). As there, $`\lesssim`$ permits subpower losses in $`H`$ and $`\asymp_*`$ is the two-sided version. A saving by a fixed power means a bound by $`H^{-\rho}`$ for some fixed $`\rho>0`$.

Take $`\asymp_* K`$ points $`s`$ on the circle, at mutual distances $`\gtrsim1/X`$. Use the occupancy estimate [Joint Paths (11)](../joint-large-values/paths.md#1-separated-samples-and-occupancy) at these points, with fixed positive exponents. In detail let $`n_q(U)`$ count points with a reduced fraction of denominator $`q`$ within distance $`U/X`$. Assume

```math
\sum_{Q\le q<2Q} n_q(U)^2\ll K Q U H^{-\delta_0}
  \qquad(Q,U\ge1,\ Q U\le K H^{\delta_1}) \tag{8}
```

for some fixed $`\delta_0,\delta_1>0`$.

Suppose each point has $`\gtrsim\ell`$ distinct positive integers $`m\asymp_* L`$, and all the corresponding $`m s`$ lie in a given set of $`\lesssim K'`$ bins of length comparable to $`1/Y`$ from a partition into equal intervals. Here

```math
1\le E\le\ell\lesssim L,\qquad
K'=h\ell^2/E,
```

and $`\ell`$ grows by a positive power up to subpowers.

**Lemma 2.** One must have

```math
\ell/E\gtrsim\Lambda
  =\min\left(\frac N{L^2},\frac{\sqrt N}{h^{1/4}\sqrt L}\right).
```

## 2. The other endpoint

Let $`y`$ be representatives at the centers of the right bins, hence $`\lesssim K'`$ points at spacing $`\gg1/Y`$. If $`P\ge1`$ with $`K' P^2/Y^2`$ saving a fixed power, then

```math
\sum_{\Delta\lesssim P}
\#\{y:\|\Delta y\|\lesssim P/Y\}^{\,2}\lesssim K' P. \tag{9}
```

The indices in such sums are positive integers, and $`\|\cdot\|`$ means distance to the nearest integer.

We include the changes to the [weighted count of common denominators](../square-root-grid/occupancy.md#1-statement-and-reduction), in particular allowing $`P>K'`$. It suffices to prove, for $`Q,U\ge1,\ P_1=Q U\lesssim P`$,

```math
\sum_{q\asymp Q} n'_q(U)^2\lesssim K' P_1
```

with $`n'_q`$ defined on the $`y`$ with scale $`Y`$ in place of $`X`$. Indeed for $`\Delta\asymp D`$ reduce the approximation to a fraction of denominator $`q\mid\Delta`$, using $`U\asymp_*\max(1,P/D)`$. Cauchy–Schwarz over the divisors and counting multiples gives (9) upon summing the costs $`\lesssim (D/Q)K' Q U`$ over dyadic ranges.

If the asserted bound on reduced fractions fails, on some subsequence $`D_1`$ denominators each occur at $`\asymp n`$ points with $`D_1 n^2\gtrsim K' P_1 H^\rho`$ for a fixed $`\rho>0`$. But $`n\lesssim P_1`$ by spacing. Thus we have the hypothesis for the witness calculation there, with $`D_1 n\gtrsim K' H^\rho`$.

In detail we can select $`K''\lesssim K'`$ points of comparable degree $`z`$ among those denominators with

```math
K'' z\asymp_*D_1 n,\qquad z\gtrsim H^\rho,\qquad
D_1\lesssim K''^2 z^2/(K'P_1).
```

Use [the witness and character estimates](../square-root-grid/occupancy.md#2-counting-witnesses) there with $`J\asymp_* QP_1/Y`$. They use the incidences and spacing just described, polynomial scales and that $`P_1/Y`$ saves a fixed power. Any two different approximations at one point give a nonzero determinant of magnitude at most $`J`$ on taking the slack large enough. Thus $`z\lesssim J`$ by spacing of the fractions. Their §§2–4 give

```math
D_1 n z\lesssim D_1^2 n J/Q
  +D_1^{5/4}Q^{1/4}\sqrt{n U J}.
```

The ratios of the terms on the right to the left satisfy respectively

```math
\frac{D_1 J}{Q z}\lesssim \frac{K' z}{Y}
  \lesssim\frac{K' P^2}{Y^2},\qquad
  \frac{D_1^{1/4}Q^{1/4}\sqrt{U J}}{z\sqrt n}
  \lesssim \frac{(K' Q P_1)^{1/4}}{\sqrt Y}
  \lesssim\left(\frac{K'P^2}{Y^2}\right)^{1/4}.
```

Both give the required contradiction.

## 3. Label factors and two double steps

Suppose $`\ell/E\le\Lambda H^{-\rho}`$ for fixed $`\rho>0`$. We take all relevant exponents along a subsequence. Use the same graph and pruning as in [Joint Paths §2](../joint-large-values/paths.md#2-repeated-multiplier-choices), with $`P'=L`$. Here a point $`s`$ is called a row and a right bin is indexed by its representative $`y`$. We detail the parameters, using $`B`$ for the bin divisor scale.

Keep $`\asymp_*\ell`$ edges per row. After dyadic selection there is a band of right degrees of scale $`Z`$ carrying $`\gtrsim K\ell`$ edges. The total number of bins gives $`Z\gtrsim L^2 E/\ell`$. Use the [frequent divisor construction](../square-root-grid/paths.md#5-a-repeated-small-graph) at these degrees. As in Joint the construction is valid for the larger label bound $`L\le H`$. The threshold parameter can go to zero slowly enough to dominate all subpower losses, including the divisor bound up to any needed fixed power of $`H`$. It gives subpower many copies per vertex recording the frequent divisors and for a bin also a branch residue. There remain $`\gtrsim K`$ rows, and each surviving row and bin copy has at least $`\gtrsim\ell`$ and $`\gtrsim Z`$ edges respectively.

Write $`R_s\asymp_* R`$ for the adjusted divisor on a row copy and $`B_y\asymp_* B`$ and $`j_y\bmod B_y`$ for the feature on a bin copy, with representatives $`0\le j_y<B_y`$. Use representatives $`s,y\in[0,1)`$.

Every edge has

```math
m=a R_s B_y,\qquad S_0=\frac L{R B},\qquad a\asymp_*S_0,\qquad
|a R_s s-\sigma_y-J|\lesssim S_0 R/X,\quad
\sigma_y=(y+j_y)/B_y,\quad J\in\mathbb Z.
```

The same frequency bounds at the two vertices give

```math
R\lesssim L/\ell,\qquad B\lesssim\sqrt{\ell/E},
  \qquad S_0\gtrsim\sqrt{\ell E}.
```

Here the second bound uses $`Z\lesssim L^2/B^2`$ from counting labels and branches. In particular $`S_0`$ grows by a positive power.

For any fixed number $`k`$ of double steps put $`D=R S_0^k`$. By the [repeated path count](../joint-large-values/paths.md#2-repeated-multiplier-choices) the following three ratios cannot all save fixed powers

```math
\frac{K}{D^2 B^k},\qquad
  \frac{K D}{R^2 X B^k},\qquad
  \frac{D^2}{R X}.
```

This uses only (8) and we may ignore $`E`$ here. If $`S_0\lesssim\sqrt h`$ use the first $`k`$ with $`D\ge\sqrt h L H^\theta`$, $`0<\theta<\epsilon/10`$. As in [Joint Paths §3](../joint-large-values/paths.md#3-choosing-the-path-length), $`k\ge2`$ and all three ratios save fixed powers, using just $`N\ge H^{5/2+\epsilon}`$.

Thus $`S_0^2/h`$ grows as a positive power. Take $`k=2`$. The three ratios become

```math
\frac h{S_0^2},\qquad
  \frac{L^3}{N R^3 B^4},\qquad
  \frac{L^3}{N h R^3 B^4}.
```

We must have

```math
L^3\gtrsim N R^3 B^4. \tag{10}
```

## 4. Three edges

Count paths $`s\to y_1\leftarrow s_1\to y`$, using the copies. Write $`a,b,c`$ for their positive edge labels after division, and $`J,J',J''`$ for the respective branch integers. Impose

```math
(a,b,J-J')\lesssim1,\qquad(c,b)\lesssim1.
```

This costs only a vanishing proportion of choices at each of the last two steps by the [repeated-step exclusions](../square-root-grid/paths.md#6-repetition-and-recovery). In detail, after fixing the first edge, avoid large divisors of $`a`$ dividing $`b`$ and fixing $`J'`$ to $`J`$ modulo that divisor. At the third step avoid large divisors of $`b`$ dividing $`c`$. These are exactly the exclusions at the first reverse and second forward step there, respectively.

There are $`\gtrsim K\ell^2 Z\gtrsim K L^2 E\ell`$ such paths. Each supplies a record consisting of the two endpoint copies and a triple of integers

```math
(A_1,A_2,A_3)=(a c,b,c(J-J')+b J''),\qquad (A_1,A_2,A_3)\lesssim1.
```

Here the gcd is bounded by $`(c,b)(a,b,J-J')`$. Eliminating $`y_1,s_1`$ gives

```math
A_1\asymp_* S_0^2,\qquad A_2\asymp_* S_0,\qquad
|A_1 R_s s-A_2\sigma_y-A_3|\lesssim S_0^2 R/X. \tag{11}
```

A fixed record gives subpower many choices of labels $`a,b,c`$ by divisor counting. With the endpoints and labels given, $`\tau=R_{s_1}s_1`$ must satisfy

```math
\|b\tau-a R_s s\|,\ \|c\tau-\sigma_y\|
  \lesssim S_0 R/X.
```

Thus it lies modulo one in subpower many intervals of length $`\lesssim R/X`$. Indeed subtracting any one solution and cross multiplying incurs error $`\lesssim S_0^2 R/X\le H^{o(1)} L/Y=o(1)`$, so the corresponding nearest integers must have the exact ratio, including the case both are zero. This gives distance $`\lesssim R/X`$ to a multiple of $`1/(b,c)`$. Counting choices of $`R_{s_1}`$, then branches for $`s_1`$ and using spacing, we have $`\lesssim R^2`$ choices of the interior row copy. Guessing $`B_{y_1}`$ costs a further $`\lesssim B`$ choices. This determines the first original edge label and hence $`y_1`$ and its copy, and then both remaining edges are specified.

It follows that the number of distinct records is at least

```math
\gtrsim K L^2 E\ell/(R^2 B)=K S_0^2 B E\ell. \tag{12}
```

## 5. The endpoint ranks

At fixed endpoint copies take all integer triples satisfying the upper bounds of (11), allowing signs and dropping the gcd restriction. Choose the common subpower slack large enough. Rank at most one contributes at most subpower many records by primitivity up to subpowers. Rank three admits at most $`\lesssim S_0^5 R/X`$ triples there, by the covolume argument of [the endpoint bound](../square-root-grid/paths.md#2-the-endpoint-bound) with the three scales $`S_0^2,S_0,S_0^2 R/X`$.

Since there are $`\lesssim K K'`$ endpoint pairs, the ratios of these two contributions to (12) are bounded respectively by

```math
\lesssim \frac{h\ell R^2 B}{L^2 E^2}
  \lesssim \frac{h(\ell/E)}{N^{2/3}},\qquad
  \lesssim \frac{\ell L^2}{N R^2 B^4 E^2}
  \lesssim \frac{(\ell/E)L^2}{N}.
```

We used (10) in the first estimate. Both save fixed powers by our hypothesis on $`\ell/E`$. For the first one use also

```math
\frac{h\Lambda}{N^{2/3}}\le\frac{h^{3/4}}{N^{1/6}\sqrt L}
  \lesssim\frac{h^{3/4}}{N^{1/3}}
```

since $`L^3\gtrsim N`$.

Hence (12) is attained at rank two, after selection of a dyadic band $`g`$ of the number of triples at the endpoint pair. Set $`P=S_0^3/g`$.

There must be

```math
\gtrsim K B E\ell P/S_0\quad\text{endpoint pairs},
  \qquad P\lesssim h\ell S_0/(B E^2), \tag{13}
```

by the upper bound $`K K'`$ up to subpowers. We may assume $`P\ge1`$ up to subpowers, since at these pairs the projection to the first two coordinates has rank two and is injective on the plane. Indeed compare any triple with one actual record having $`A_2>0`$. Proportional first two coordinates would give the same proportion at the last by cross multiplication using the second coordinate, since

```math
S_0^3 R/X\le L^2/Y=o(1).
```

Triangulate in normalized coordinates as in [the endpoint argument](../square-root-grid/paths.md#2-the-endpoint-bound), using again the three scales above. The normalized points lie in a planar region of subpower area, so there is a triangle of area $`\lesssim1/g`$. The two integer differences of its vertices give a nonzero determinant in the first two coordinates, of absolute value $`\Delta\lesssim P`$. Expanding the other two minors gives

```math
\|\Delta R_s s\|\lesssim R P/X,\qquad
\|\Delta\sigma_y\|\lesssim S_0 R P/X.
```

In particular $`\|\Delta y\|\lesssim P/Y`$ by multiplying by $`B_y`$.

By (13) we have $`R P\lesssim K`$ and

```math
K' P^2/Y^2
  \lesssim \frac{h\ell^4 L^2}{N^2 R^2 B^4 E^5}
  \le \frac{h(\ell/E)^4 L^2}{N^2},
```

which saves a fixed power by (1) and $`\ell/E\le\Lambda H^{-\rho}`$.

Let $`b_e`$ count the original rows satisfying $`\|e s\|\lesssim R P/X`$. Then (8) and the same reduction to denominators as in §2 give

```math
\sum_{e\lesssim R P} b_e^2\lesssim K R P H^{-\delta_0}.
```

Consequently

```math
\sum_{\Delta\lesssim P}\left(\sum_{r\asymp_*R} b_{\Delta r}\right)^2
  \lesssim K R^2 P H^{-\delta_0},
```

by Cauchy–Schwarz and the divisor bound. Use Cauchy–Schwarz again against (9), allowing also the subpower multiplicity of copies. The endpoint pairs therefore number at most

```math
\lesssim \sqrt{K K'} R P H^{-\delta_0/2}
  =\frac{K B E\ell P}{S_0}
  \frac{H^{-\delta_0/2}}{B^2 E^{3/2}}.
```

This contradicts (13), completing the proof.
