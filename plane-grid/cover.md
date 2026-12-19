# Reduction to the cubic estimates and conclusion

[Main results and proof index](README.md)

[Statements](README.md) · [Mixed estimate](mixed.md) · [Sparse cube](cubic.md)

## 1. Shifted labels in a grid

Use (1) of the statement. For any integer $`b\ge1`$ and $`L>0`$ we have

```math
|\mathcal B_1\cap b[N L]|
  \ll I D^2+\frac{L IJ D^2}{H}. \tag{5}
```

The constant is absolute. Write $`b/g=r/s`$ in lowest terms. At a given denominator $`d\le D`$ use $`i=dx_v,\ j=dy_v`$. For $`v=bm`$,

```math
s(Ai+Bj)=rmd,\qquad 1\le m\le NL.
```

The points belong to the lattice with $`rd/\gcd(s,d)`$ dividing $`Ai+Bj`$. This is its index by primitivity. They lie in the rectangle of half-lengths $`dI,dJ`$ and the strip $`|Ai+Bj|\le rd NL/s`$. Their intersection has area at most $`4d^2 IJrL/(sH)`$ by slicing along the direction of the larger scaled coefficient.

Include the origin. If the points span the plane then their number is at most a constant times this area divided by the index. Indeed a triangulation using every point has at least the number of points minus two triangles, each having area at least half the index. There must be at least one triangle. The result is $`O(d IJ L/H)`$ since $`\gcd(s,d)\le s`$. If they lie on a line through zero then each nonzero first coordinate gives at most one point, hence $`O(dI)`$ shifted points. Summation over $`d`$ proves (5).

We first prove (4) of Theorem 2. The unrestricted $`R`$ may be discarded by the union bound. We may work on a further subsequence of any subsequence. A short grid in this proof has length $`N^{1+o(1)}`$. When $`H\ge N^\epsilon`$ for fixed $`\epsilon>0`$, (5) gives $`o(N)`$ shifted labels on every short grid, uniformly at any such length. This continues to hold with any fixed enlargements of the box and subpower changes to the denominator bound.

## 2. Polynomial normalization

By [the polynomial-height sublist theorem](../fixed-height/README.md), take an almost-covering sublist all of whose labels are divisible by some $`G`$ and are polynomially bounded after division by $`G`$. Time dilation preserves the miss probability and the resulting grid can be multiplied by $`G`$. The part of $`U`$ retained is still tight in translated progressions after division. In fact divisibility restricts the indices in a progression to one residue class if any indices qualify.

Write $`g/G=p/q`$ reduced. Keep using the list names for the retained divided labels. Omit $`\mathcal B`$ if $`|\mathcal B|=o(N)`$. Otherwise take $`|\mathcal B|\gg N`$. In particular $`IJ=N^{1+o(1)}`$, since summing the bound $`O(d^2 IJ)`$ on the number of rows at denominator $`d`$ gives $`|\mathcal B|\ll D^3 IJ`$. We have two possible reductions.

**Several short grids.** If $`H\le N^{o(1)}`$, the labels in $`\mathcal B`$ are in $`N^{o(1)}`$ short grids. At each denominator $`d`$ we have

```math
v=p(Ai+Bj)/(qd).
```

Thus the label is divisible by $`p/\gcd(p,d)`$ and its index is at most $`2NH\gcd(p,d)/q`$. The same conclusion about grids holds at any height if only $`o(N)`$ labels of $`\mathcal B`$ are shifted, after omitting them. Indeed write $`p|B|/q=r/s`$ reduced when $`B\ne0`$. Then each axis label is divisible by $`r/\gcd(r,d)`$ with index at most $`Jd`$ by $`|j|\le dJ`$. If $`B=0`$ there are no axis labels.

**One plane.** In all other cases we may assume $`H\ge N^\epsilon`$ and a positive proportion of shifted labels. The integer pairs $`(i,j)`$ obtained by clearing denominators are in the box of half-lengths $`DI,DJ`$. At least $`|\mathcal B|/D`$ distinct points occur because a pair with a given denominator determines the label. They span the plane. Otherwise at most $`O(ID^2)=o(N)`$ shifted labels are possible, counting first coordinates and denominators. All the points satisfy $`q\mid Ai+Bj`$ by integrality, so the same lattice triangulation as in §1 gives

```math
q\ll D^3 IJ/|\mathcal B|=N^{o(1)}.
```

Also $`p`$ is polynomially bounded since $`p\mid d v`$. Solve $`Ai+Bj=qd v/p`$ at two independent rows. Integer determinants and Cramer's rule show that $`A,B`$ are polynomially bounded. They are both nonzero since $`H\ge N^\epsilon`$ and $`\gcd(A,B)=1`$.

Now use integer scale $`p`$ and rows $`(x_v/q,y_v/q)`$ in the old box. The denominator bound is still subpower, and the value of $`H`$ as defined using that box is unchanged. Absorb signs of the generators into the rows. Thus after this reduction we have exactly [the planar data](../rational-planes/README.md#1-planar-data) with polynomial bounds and a fixed power gap above $`N`$. This procedure needs no common multiple of the row denominators.

## 3. The sparse list and the presentation classes

Apply [the arbitrary-height reduction](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights) at the polynomial bound just obtained. Use a minimal almost-covering prefix sorted by speed after extraction, with the decomposition and deletions of [the mixed setup](../mixed-subcover/setup.md#1-lists-and-presentations). The lists are

* a sparse list $`W`$, of additive energy $`o(N^3)`$ counting ordered equal pair sums,
* the higher-dimensional progression classes $`P`$,
* the one-dimensional progression classes including translates.

Only $`o(N)`$ labels of $`W\cup P`$ can come from $`U`$. This follows from tightness and [the translated progression intersection argument](../narrow-cover/cover.md#1-preparing-the-lists). A positive fraction on a progression of length $`O(N)`$ contradicts sparsity by pair sums. In a higher-dimensional class, such a fraction on a fixed layer would force the horizontal coefficients into a common grid with range $`O(N)`$ up to bounded factors. Enlarging each index length by a fixed large $`T`$ gives $`O(TN)`$ possible values but $`\gg T^2N`$ distinct indices and no relations. The tail of the fixed parts has arbitrarily small mass. Delete the $`o(N)`$ labels in question before using the presentations, with fresh internal elections. Losses in coverage are $`o(1)`$ and prefix minimality persists.

In particular $`W\cup P\subseteq\mathcal B`$ and, writing $`H(v,w)=\max(v,w)/\gcd(v,w)`$, we have from the pruning in the setup

```math
\#\{(v,w)\in(W\cup P)^2:H(v,w)\le C_1 N\}=o_{C_1}(N^2)
  \quad(C_1>0\text{ fixed}). \tag{6}
```

The deletions giving this estimate have negligible total winning length and are made as in that setup. They may be made after the deletion from $`U`$.

If $`\mathcal B`$ is empty or on $`N^{o(1)}`$ short grids, use [the limit lemma for medium pairs](../medium-pairs/README.md#3-the-limit-argument), assigning all of $`W`$ to its gridded part. This proves (4) in the first case of §2.

In the one-plane case each fixed positive-density layer of a merged presentation of $`P`$ has a positive proportion of rows in the plane. Omit layers with zero limiting proportion and use the subgroup generated by retained layers for the offsets. The [lift of a presentation](../rational-planes/transfer.md#1-lifting-a-presentation) supplies a rational row lift on all fixed enlarged horizontal boxes and fixed layer combinations. Its matrix entries have subpower denominators and the rows stay in fixed multiples of the original box. This applies on further subsequences simultaneously at each fixed finite stage by diagonalization. Clearing any fixed denominators by a fixed overall scaling simply scales the integer generator multiplier. In particular the positive raw labels in every required enlarged layer have the stated form.

Here and below all mixed observations use exactly the bounding windows and fixed dilations in [the reduction at polynomial height](../grid-blocks/cover.md#1-what-is-needed-at-arbitrary-heights). By that reduction and [the substitution lemma](../free-colors/README.md), it suffices to establish the two unconditional cubic estimates (5) and (6) of [the mixed setup](../mixed-subcover/setup.md#2-counts-and-conditioning) in the joint limiting laws. They are proved in [the mixed calculation](mixed.md) and [the sparse calculation](cubic.md) respectively. The [covering argument after these estimates](../step-separation/conclusion.md) now gives (4), with no hypothesis on the steps of the one-dimensional classes. This includes the case where that part is initially empty.

## 4. Fixed exponents and simultaneous sublists

For Theorem 2, if $`\rho\to\infty`$ first choose $`L'_N=\min(L_N,\sqrt{\rho})`$. Apply (4) at this diverging length factor. By (5) the grid meets $`\mathcal B_1`$ in $`o(N)`$ labels, so removing them costs $`o(1)`$ in miss probability. This proves the final assertion.

For Theorem 1 fix $`K`$. Choose $`p_*>0`$ so [the common-start measure bound](../uniform-turnover/transfer.md#1-a-common-comparison) gives miss at least $`p_*`$ for at most $`.51N`$ labels and large $`N`$. Fix $`0<\gamma<p_*/4`$. An almost cover must eventually have more than $`(.51+\gamma)N`$ labels by the union bound.

There are $`\xi,c_0>0`$ and $`C_0\ge1`$ such that, under the size assumptions of Theorem 1 on $`\mathcal B,U`$,

```math
p_N(\mathcal B\cup U)<2c_0\quad\Longrightarrow\quad
|(\mathcal B\cup U)\cap b[C_0 N]|>(.51+\gamma)N
  \quad\text{for some }b\ge1 \tag{7}
```

for all sufficiently large $`N`$. Otherwise take counterexamples with $`\xi=2c_0=1/j`$, $`C_0=j`$ at increasing sizes. Apply Theorem 2 to them with $`L_N=j`$ along this sequence, contradicting the bound on the size of almost covers. Decrease $`\xi`$ if necessary to be less than $`1/10`$, so $`ID^2=o(N)`$.

Use $`c=c_0`$ and $`\eta=c_0/4`$. If $`p_N(V)<c`$, omitting $`R`$ gives the hypothesis in (7). In (5) at $`L=C_0`$ the right side is $`O(ID^2+C_0 N/\rho)`$, so for $`\rho\ge C`$ with a sufficiently large $`C\ge C_0`$ fewer than $`\gamma N`$ of the witnesses are shifted. This proves (2) and its axis version.

The same implication without the axis clause applies to every sublist of $`V`$ with the same constants. This is the input of [the canonical grid argument](../step-separation/README.md#3-positive-exponents-and-canonical-grids), giving (3). When $`\rho\to\infty`$ use that argument with $`L'_N`$ above and delete the $`o(N)`$ shifted labels on the resulting grid as before. This completes both statements.
