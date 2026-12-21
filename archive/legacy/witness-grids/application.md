# Applying the restricted bounds to rational assignments

## 1. The assignment

Use the [rational assignment setup](../width-source/rational.md#1-statement-and-scales), with

```math
N=H^{\nu+o(1)},\qquad \nu>7/3.
```

This chapter proves the same assignment estimate with this smaller exponent gap. We include both the translated and the smaller-speed variants. In particular the notation of (1) there is

```math
M=N/D_0,\qquad D_0\asymp_* H^\omega,\qquad
D_0 K\asymp_*H^k,\qquad D_0 P=D_0 Q U\asymp_* H^p,
```

where $`0\le\omega\le1`$ and $`0\le p\le k\le2`$. Use [the same loss convention](witness.md). The ordinary and translated cases have $`\omega=0`$ and $`D_0=1`$.

Argue by contradiction with an assignment of $`\gtrsim K`$ of the representative points to reduced fractions of denominators $`q\asymp Q`$ at offsets of size $`U`$ as there, using $`\lesssim K^2/P^2`$ distinct denominators. Use all the preparations of [the first reductions](../width-source/rational.md#2-the-first-reductions) up to the scalar step in the principal obstruction argument. In particular, the class $`B`$ of lifts and retained lower bound on both the $`X,Y`$ lift norms are the same. We give the change at that scalar step first, since the previous spacing bound using $`H R_Z/N`$ can fail with the new $`\nu`$.

## 2. The principal obstruction

The principal obstruction would give $`B\lesssim1,\ D_0 Q\asymp_*H^{3/2}`$ and $`\gtrsim D_0 Q/H`$ denominators each with $`\gtrsim Q`$ coarse measure. These results are unchanged since $`D_0 Q/N`$ still saves a fixed power.

At each of these denominators we have scalar magnitude $`\gtrsim1`$ on measure $`\gtrsim D_0 Q`$ in the fine variable. Use the scalar arithmetic split of [One grid](../one-grid/rational.md#2-a-principal-obstruction), or its [two-scale form](../grid-offsets/short.md#5-principal-terms-in-the-second-estimate). Keep one sign and one separated term as needed. For $`\gtrsim D_0 Q/H`$ denominators we can take a divisor $`d_Z`$ per denominator, of a common dyadic scale, giving

```math
r_Z=q/d_Z,\qquad L_Z=H/d_Z,\qquad
R_Z\asymp_*D_0 r_Z,\qquad
\|T_Z F_{r_Z}\|_2^2\gtrsim R_Z. \tag{1}
```

Indeed the lift multiplicity is at most $`d_Z`$. The operator $`T_Z`$ here includes the real spectral cutoff and deletion of the arithmetic principal character at bounded up to subpower offsets or its low real frequencies otherwise. The omitted terms are negligible as in those proofs. By the same arguments

```math
H\lesssim R_Z\lesssim H^{3/2}.
```

For example one uses the trivial operator bound and the single-modulus input bound $`E_{r_Z}\lesssim1`$ to get $`R_Z\lesssim L_Z^2`$, and $`R_Z\asymp_*H^{1/2} L_Z`$. These inputs use one common smooth envelope over the dyadic ranges for the real frequency variable in the original Fourier profile.

Let $`D`$ be the number of distinct $`r_Z`$ here. Keep one $`q`$ for each. We will prove $`D\lesssim1`$. Use windows of radius $`\lesssim D_0/N`$ about the reduced fractions of these denominators, large enough for all the inputs as in [the scalar overlap argument](../width-source/rational.md#3-scalar-inputs-with-high-overlap). At each fixed $`r_Z`$ they are disjoint since $`R_Z/N`$ saves a power.

Split each input by window multiplicity at its actual frequency. In doing so we keep $`T_Z`$ including all its spectral modifications as a fixed operator on the pieces. For multiplicity one, the sum of squared input norms over $`r_Z`$ is $`\lesssim1`$ by Parseval. The squared operator norm is $`\lesssim R_Z`$ by [the character bound with bounded offsets](../one-grid/blocks.md#3-characters-and-the-real-frequency) or [its generalization at the fine scale](../grid-offsets/short.md#3-character-estimates). Thus these pieces give $`\lesssim R_Z`$ in total on the left of (1).

On a dyadic piece of multiplicity $`Z\ge2`$ the sum of squared input norms is $`\lesssim Z`$. Every supporting numerator $`a`$ at $`r_Z`$ has at least $`Z-1`$ witnesses among the other denominators, with

```math
J\lesssim r_Z R_Z/N
```

in the notation of [the witness estimates](witness.md). In fact for each other window covering the frequency, the difference of the two reduced fractions is nonzero modulo one. Multiplying by the two denominators gives the required nonzero integer representative of $`a\rho`$ modulo $`r_Z`$ for the other denominator $`\rho`$. We take a sufficiently large common subpower slack in $`J`$.

Write the input on this piece as a sum of inputs indexed by the witnesses. At every point divide the input equally among the at least $`Z-1`$ available witnesses. The summed squared input norms are now $`\lesssim1`$. By Cauchy over the at most $`D`$ witnesses and [the one-witness bound](blocks.md#3-the-scalar-one-witness-version) the total output squared norm over $`r_Z`$ on this piece is at most

```math
\lesssim D L_Z (1+ L_Z R_Z/N).
```

This saves a fixed power over $`D R_Z`$ since $`L_Z/R_Z\lesssim H^{-1/2}`$ and $`H^2/N`$ saves a power.

Summing squared norms using Cauchy over logarithmically many pieces and comparing to (1) gives $`D\lesssim1`$. Thus one fixed $`r_Z`$ accounts for $`\gtrsim D_0 Q/H`$ denominators. Since each is a multiple of $`r_Z`$ we have $`D_0 Q/H\lesssim Q/r_Z`$ and hence $`R_Z\asymp_*H`$. This restores all the inputs to the final common-divisor argument there, so the principal obstruction is impossible.

## 3. Selection of the first term

Use [the nonprincipal reductions](../width-source/rational.md#2-the-first-reductions) through the estimates before (3) there. We have a selected first-position term at a common lift class $`B`$ and with parameters

```math
\begin{gathered}
d\asymp_* H^\beta,\quad 0\le\beta<1,\qquad
L=H/d,\qquad
A=(B/s)r,\quad r=q/\delta,\quad\delta=(d,q),
  \quad s=d/\delta\lesssim1,\\
R\asymp_* r U\asymp_* H^{p-\omega-\beta},\qquad
U\asymp_* H^u.
\end{gathered}
```

We fix $`s`$ and the selected separated term and signs, allowing one $`d`$ per point of the retained portions. The squared lift norm is $`\gtrsim H^{3-k}`$ on coarse measure $`\gtrsim K`$. The bounds from that proof give

```math
2(p-\beta)>\nu,\qquad 3k\ge2p+\nu. \tag{2}
```

They use $`H^2/N`$ saving a fixed power. The exponent conclusions in (3) of that proof are no longer needed.

We first allow all the assigned denominators. We can also work with any further restriction to denominators still accounting for $`\gtrsim K`$ coarse measure. Group the available denominators by the number of original assigned representatives at each. Retain a dyadic group of $`D`$ denominators with that same measure lower bound up to subpowers. Thus

```math
D\lesssim H^{2k-2p},\qquad n\lesssim K/D \tag{3}
```

where $`n`$ bounds the number of representatives per denominator in this group. For each fixed $`q,d`$ the output restriction on the retained portions, reduced modulo $`A`$, is covered by at most $`n`$ sets as in [the restricted block estimate](blocks.md#2-restricting-the-output). Indeed one representative specifies a numerator $`a\bmod q`$ and a coarse-offset interval of length $`\lesssim1`$, even with the fixed shift used at bounded offsets. The lift variable $`w`$ satisfies $`w\equiv a/g\bmod q`$, where $`g=b/B`$ is coprime to $`q`$. Thus all these lifts give one residue modulo $`r\mid q`$.

Choose a sufficiently small fixed $`\gamma>0`$. As in [the deletion bound](../width-source/rational.md#2-the-first-reductions) omit multipliers of magnitude above $`L H^{-\gamma/2}`$ with negligible error in the pointwise lift norm. This leaves precisely operators of [the block setup](blocks.md#1-setup), including removal of spectral sets of measure

```math
Y\lesssim H^{j\gamma}
```

with a fixed $`j`$ independent of $`\gamma`$. The earlier principal deletions are included here. They have measure $`\lesssim1`$, since at bounded up to subpower offsets the smooth cutoff has that size, and at growing offsets only low real frequencies are dropped for that character.

## 4. Projected witnesses

Use [the first-position projection](../width-source/rational.md#5-the-first-position-on-sparse-families) with the denominators of (3) here. The input frequencies $`w/A\pm v/(M b)`$ project by $`B/s`$ into windows of radius $`\lesssim U/M`$ about reduced fractions of denominator $`r`$. Use a common subpower enlargement and take the windows of all the $`\lesssim D`$ distinct reduced denominators. At any one denominator the windows are disjoint, since $`R/M`$ saves a power by $`\nu>2`$.

As there, split the inputs by the multiplicity of the windows at the projected frequency while keeping the modified operators fixed. Choose one dyadic multiplicity $`Z`$ giving a summed squared output after lifting and restriction of $`\gtrsim H^3/D_0`$. We record the bounds explicitly. For the squared input norms $`E_A`$ on the chosen pieces we have

```math
\sum_A E_A\lesssim (H/D_0) Z \tag{4}
```

by Parseval. For each fixed $`r`$ there are at most $`\lesssim H^\beta`$ possible $`q,d`$, since each choice of $`d`$ determines $`\delta=d/s`$ and $`q=r\delta`$. Lifting the output from $`A`$ to $`Bq`$ has multiplicity at most $`d`$. Thus by the spectral cutoff

```math
H^3/D_0\lesssim H^{2\beta} L^2 H^{-\gamma}
(H/D_0) Z,
  \qquad Z\gtrsim H^\gamma. \tag{5}
```

Arguing as in §2, every supporting residue modulo $`r`$ at this multiplicity has at least $`Z-1`$ witnesses among the other denominators, with

```math
1\le J\lesssim r R/M.
```

In particular $`r`$ grows, and $`J/r`$ saves a power. The first inequality, obtained because a nonzero integer must fit in the range, gives

```math
u+\omega\le 2p-2\beta-\nu. \tag{6}
```

For any one denominator $`\rho`$ witnessing a residue $`a`$, we have $`a\rho\equiv h\bmod r`$ with $`0<|h|\le J`$. There are at most $`(\rho,r)`$ possible classes of $`a`$ for each $`h`$, with $`(\rho,r)\mid h`$. This gives $`O(J)`$ classes per witness, so the total number of supporting residues at each $`r`$ satisfies

```math
J_0\lesssim D J/Z. \tag{7}
```

Use (1) of [the block estimates](blocks.md#1-setup) in place of the spectral cutoff bound in (5). Using (4) and cancelling $`H^{2\beta} L^2(H/D_0)\asymp_*H^3/D_0`$ gives

```math
1\lesssim\frac{\sqrt{D J}}L+\frac{D J}r.
```

The first term has exponent at most $`k-1-(\nu+\omega+u)/2<0`$ by (3). Thus $`D R/M\gtrsim1`$, giving

```math
p+\beta\le2k-\nu\le4-\nu<5/3. \tag{8}
```

## 5. Restricting the real bins

Fix $`\epsilon>0`$ sufficiently small in terms of $`\nu-7/3`$, with also $`\epsilon<\nu-2`$. Choose the earlier $`\gamma`$ small enough that $`2j\gamma<\epsilon`$. Set

```math
V=H^v,\qquad v=\max(0,u+2-\nu+\epsilon).
```

Thus $`1\le V\lesssim U`$. We have $`L/V\gtrsim\sqrt r`$. Indeed the exponent of $`L^2/(V^2 r)`$ is

```math
2-p-\beta+\omega+u-2v.
```

At $`v=0`$ this is positive by (8). For $`v>0`$ it is at least

```math
3\nu-2-3p+\beta+2\omega-2\epsilon
  \ge 6\nu-14-2\epsilon>0
```

by (6) and (8).

Use (2) of [the restricted estimates](blocks.md#2-restricting-the-output) with (3), (4) and (7), summing as in §4. Since $`n J_0 Z/r^2\lesssim K U/M`$, this gives

```math
1\lesssim (1+Y^2)\frac{K U}{M V}
  +\frac{V\sqrt{D J}}L
  +\frac{V D J}{L\sqrt r}. \tag{9}
```

The first term has exponent at most $`2j\gamma-\epsilon<0`$. By (3) the second and third terms have exponents bounded respectively by

```math
v+k-1-(\nu+\omega+u)/2,\qquad
v+2k-1-\nu-(p+\beta+\omega+u)/2.
```

If $`v>0`$ these are both at most $`7-3\nu+\epsilon<0`$ by (6), (8) and $`k\le2`$. Thus $`v=0`$ and only the third term can contribute. This requires

```math
p+\beta\le6-2\nu<4/3<\nu-1. \tag{10}
```

## 6. Few scalar denominators in the remaining range

Now use the scalar lower bound on the retained portions. In [the high overlap argument](../width-source/rational.md#3-scalar-inputs-with-high-overlap) follow the calculation through (6) there. All these estimates need only $`p>1`$ and $`\nu>2`$. A piece of polynomial multiplicity $`H^{\zeta+o(1)}`$ contributing the required scalar lower bound would give $`\zeta\ge\nu-2`$. Spacing there would then require $`p\ge\nu-1+\beta_Z`$ for the scalar gcd exponent $`\beta_Z\ge0`$, contradicting (10).

Consequently we can use [the subpower multiplicity estimate](../width-source/rational.md#4-the-number-of-scalar-families) unchanged. On a further family retaining coarse measure $`\gtrsim K`$, there are at most $`\lesssim H^{2-k}`$ distinct scalar reduced denominators $`r_Z=q/d_Z`$. Since $`d_Z\lesssim H`$, there are at most $`\lesssim H^{3-k}`$ available $`q`$.

Repeat §§3–5 with these denominators and the same $`X`$ terms and scales. The new $`D`$ in (3) also satisfies $`D\lesssim H^{3-k}`$. All the estimates through (9) hold with the new selection, still with $`v=0`$. This time the third term on the right of (9) has exponent at most

```math
2-k+3p/2-\nu\le 2+5p/6-4\nu/3<0
```

by (2), (10) and $`\nu>7/3`$. This is the required contradiction.
