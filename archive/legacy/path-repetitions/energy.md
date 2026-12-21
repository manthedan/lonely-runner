# A common set of small doubling

[Main results and proof index](README.md)

Allow uniform factors $`P^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$ as $`P\to\infty`$.

## 1. Hypotheses

Let $`g>0`$ be fixed, $`S=P^g`$ and $`M=P^{2/3}S`$. Let $`K`$ be a centrally symmetric parallelepiped about zero in $`\mathbb R^3`$ and $`\Lambda`$ a rank-three lattice with

```math
\frac{\operatorname{vol}(K)}{\det\Lambda}
  \lesssim P S.
```

Suppose $`Y\subset K\cap\Lambda`$ consists of pairwise nonproportional nonzero vectors and has $`|Y|\lesssim M`$. Suppose there are $`\gtrsim P^2`$ **distinct** sublattices $`L`$ of prime indices $`p_L\asymp_*P`$. Repetitions of $`p_L`$ are permitted. Assume each has a distinguished set $`Y_L\subset Y\cap L`$ of size $`\gtrsim S`$ such that

```math
\max_{\pi}\#(Y_L\cap\pi)\le 10^{-3}|Y_L|,
\tag{E1}
```

where $`\pi`$ runs over linear planes in $`\mathbb R^3`$.

**Lemma 1.** There exists $`A\subset Y`$ with

```math
|A|\asymp_* M,\qquad |A+A|\lesssim M
```

and $`\gtrsim P^2`$ of the sublattices still satisfy $`|A\cap Y_L|\gtrsim S`$.
We may ensure on these sublattices that $`|A\cap Y_L|\ge |Y_L|/2`$. Thus the distinguished sets $`A\cap Y_L`$ have less than one percent of their elements on any real plane through zero, or reducing to any one line in $`\Lambda/p_L\Lambda`$.

## 2. Translated triples

Keep $`\asymp_*P^2`$ of the sublattices. By (E1), $`K\cap L`$ spans $`\mathbb R^3`$, so

```math
|2K\cap L|\lesssim S.
```

Indeed triangulate the convex hull with all lattice points as vertices. Each tetrahedron has volume at least $`\det L/6`$, and the number of vertices is at most four times their number. The preimage in $`\Lambda`$ of any line modulo $`p_L`$ has index $`p_L^2`$. Hence at most $`\lesssim S/P`$ points of $`Y_L`$ reduce into that line if these points span $`\mathbb R^3`$. Otherwise apply (E1). Thus the same fraction $`10^{-3}`$ as in (E1) also applies to any line of reductions for all sufficiently large $`P`$.

Discard points lying in fewer than $`P^{4/3}/H`$ distinguished sets for a sufficiently large common subpower $`H`$. As $`M P^{4/3}=P^2 S`$, these points account for arbitrarily small subpower fractions of the original incidences. Thus on $`\gtrsim P^2`$ sublattices, the remaining set $`E_L`$ has at least $`.99|Y_L|`$ elements. Use only these sublattices and denote all remaining points by $`Y_0`$.

At least $`\gtrsim S^3`$ ordered triples $`(a,b,c)`$ of $`E_L`$ are independent over $`\mathbb R`$ and have each pair independent modulo $`p_L`$. To see this, (E1) excludes the zero vector repeated in many tuples, any real line with many vectors, and many choices of $`c`$ in the span of independent $`a,b`$. The modular bound first excludes many elements reducing to zero, then many choices of a second element proportional to any fixed nonzero reduction.

The pair of differences $`(a-b,a-c)`$ has $`\lesssim S^2`$ options in $`(2K\cap L)^2`$. Cauchy gives $`\gtrsim S^4`$ ordered pairs of the triples with the same differences. Discard the $`\lesssim S^3`$ identical pairs. The second triple is $`(a+h,b+h,c+h)`$ with $`h\ne0`$. At least one of

```math
(a,b,a+h),\qquad(a,c,a+h),\qquad(b,c,b+h)
```

is independent over $`\mathbb R`$, since the three coordinate planes in the basis $`(a,b,c)`$ have trivial intersection. Choose one such ordered triple $`(x,y,z)`$. Its first two entries are independent modulo $`p_L`$. Also $`y+z-x\in E_L`$. There are $`\lesssim S`$ choices of the original pair of triples given the chosen triple and $`L`$, by restoring the unused entry and the choice of positions. Thus each $`L`$ supplies $`\gtrsim S^3`$ additive quadruples of $`Y_0`$.

For one such quadruple, take the nonzero determinant of $`x,y,z`$ in any basis of $`\Lambda`$. It has absolute value $`\lesssim PS`$ by the volume hypothesis. It is divisible by $`p_L`$ and consequently has only boundedly many possible such prime divisors. For each choice the first two entries determine $`L`$ uniquely, as their reductions span its defining plane. The quadruples therefore give

```math
\#\{(x,y,z,w)\in Y_0^4:x+w=y+z\}
\gtrsim P^2 S^3=M^3.
```

Apply [the additive energy lemma](../common-residues/tools.md#3-additive-energy) to get $`A_0\subset Y_0`$ of size $`\gtrsim M`$ with $`|A_0+A_0|\lesssim M`$. The degree threshold at points of $`Y_0`$ gives $`\gtrsim M P^{4/3}=P^2 S`$ incidences of $`A_0`$ with the original distinguished sets, so $`\gtrsim P^2`$ sublattices satisfy $`|A_0\cap Y_L|\gtrsim S`$.

## 3. Preserving the independent triples

Take this last family. Put $`D=A_0-A_0`$. Each $`Y_L`$ is covered by subpower many translates of $`D`$. Indeed $`F=A_0\cap Y_L`$ has size $`\gtrsim S`$ and $`Y_L+F\subset2K\cap L`$ has size $`\lesssim S`$. A maximal family of disjoint translates $`y+F`$ for $`y\in Y_L`$ gives the cover. Partition $`Y_L`$ according to the translates of $`D`$, assigning a point once if there is a choice.

For a sufficiently large subpower $`H'`$ call a point $`y\in Y`$ exceptional if

```math
|(y+2D)\cap Y|<M/H'.
```

At most a vanishing subpower fraction of our sublattices have $`|Y_L|/2`$ or more exceptional points, for a suitable choice of $`H'`$. To see this, any such sublattice supplies $`\gtrsim S^2`$ ordered pairs $`y,y'`$ of distinct exceptional points in a common part, by Cauchy. We may first omit the points reducing to zero at a cost of at most $`10^{-3}|Y_L|`$. The pairs are independent over the reals and $`y'\in y+2D`$. There are $`\gtrsim S`$ choices of $`z\in Y_L`$ outside both their real span and the modular line of $`y`$. The resulting triples determine $`L`$ up to bounded multiplicity by their determinant and their rank two modulo $`p_L`$. There are $`\lesssim M^3/H'`$ such triples in $`Y`$ by the definition of exceptional. Since $`M^3=P^2 S^3`$ and the lower constants preceding the choice of $`H'`$ are uniform, the claim follows.

A maximal disjoint family of translates $`y+2D`$ for nonexceptional $`y`$ has $`\lesssim1`$ members, by counting their points in $`Y`$. All nonexceptional points lie in the union of the corresponding $`y+4D`$. Take these points as $`A`$. We have $`|A+A|\lesssim M`$ by [the sumset bound](../common-residues/tools.md#2-small-sumsets) on $`8D`$. The surviving $`\gtrsim P^2`$ sublattices have $`|A\cap Y_L|\ge |Y_L|/2`$. Repeating the independent triple count there gives $`|A|^3\gtrsim P^2 S^3=M^3`$. This proves Lemma 1.
