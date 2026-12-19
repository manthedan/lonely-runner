# Almost covers in a plane with rational row coordinates

[Main results and proof index](README.md)

This extends [the long-axis theorem](../planar-axis/README.md) to rational coordinates with individually small denominators. The generators may be arbitrarily large. We use [the rational-plane moment estimates](README.md) and [the simultaneous divisor theorem](../tight-divisor/README.md#1-any-divergent-bound-on-the-loss) to handle the absence of a common small denominator.

## 1. Statement

Let $`V`$ consist of at most $`N`$ distinct positive integers. Put

```math
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for all }v\in V)
```

for uniform time modulo one. Take $`g`$ a positive integer and $`A,B`$ integers with $`\gcd(A,B)=1`$. Use one representation per label

```math
v=g(Ax_v+By_v),\qquad
(x_v,y_v)\in\mathbb Q^2,\quad |x_v|\le I,\quad |y_v|\le J,
  \quad 1\le I\le J.
```

Write $`D`$ for the largest row denominator, the denominator at a row being the least positive integer clearing both coordinates. Put $`H=\max(|A|I,|B|J)/N`$.

**Theorem.** For each $`\epsilon>0`$ there are $`c>0`$ and $`N_0`$ depending only on $`\epsilon`$ such that

```math
N\ge N_0,\qquad p_N(V)<c,\qquad
IJ\le N^{1+c},\qquad D\le N^c,\qquad H\ge N^\epsilon
```

imply

```math
\#\{v\in V:x_v=0\}\ge cN. \tag{1}
```

In particular if $`p_N(V)\to0`$, $`IJ\le N^{1+o(1)}`$ and $`D=N^{o(1)}`$, there is a grid $`h[1,N^{1+o(1)}]`$ containing $`N^{1-o(1)}`$ labels. Here $`h`$ is a positive integer and the grid consists of its positive multiples with the indicated quotient bound.

Indeed on any subsequence with $`H\ge N^\epsilon`$ use (1). Fixing one denominator $`d\le D`$ among those rows leaves $`N^{1-o(1)}`$ labels with

```math
v=\frac{g|B|}{d}a,\qquad 1\le a\le dJ.
```

Thus $`h=g|B|/\gcd(g|B|,d)`$ works by integrality. On any subsequence with $`H\le N^{o(1)}`$, fixing a common row denominator gives the same conclusion with $`h=g/\gcd(g,d)`$ and quotient at most $`2dNH`$. The union bound gives $`|V|\ge(1-o(1))N/2`$. These two cases suffice by subsequences, or by contradiction to any fixed positive exponent tolerance in the two grid bounds. Since the number of axis labels is $`O(JD^2)`$, a polynomial saving on $`J`$ below $`N`$ forces $`H\le N^{o(1)}`$.

## 2. Reducing to polynomial labels

Suppose (1) fails at a fixed $`\epsilon`$. Take $`c\downarrow0`$ and $`N\to\infty`$, deleting the $`o(N)`$ axis labels at $`o(1)`$ cost in coverage. All remaining rows are shifted, that is, $`x_v\ne0`$. The resulting list is an almost cover. Counting possible rows by denominator gives

```math
(1-o(1))N/2\le |V|\ll IJD^3,\qquad IJ=NK,\qquad
K,1/K,D=N^{o(1)}.
```

Both generators are nonzero since otherwise $`H\le K`$. Absorb their signs in the rows.

We first dispose of $`H>N^{10}`$ along any subsequence. If two rows $`b_v,b_w`$ are independent, the nonzero rational vector

```math
\frac{w b_v-v b_w}{\gcd(v,w)}
```

lies in the kernel of $`(A,B)`$. Its denominator is at most $`D^2`$, and the minimum nonzero kernel length in the norm $`\max(|x|/I,|y|/J)`$ on **integral** rows is $`H/K`$. Thus the reduced pair height is at least $`H/(2KD^2)`$. On a ray through a shifted row there are at most $`O(ID^2)=o(N)`$ possible labels by counting the first coordinates. Hence only $`o(N^2)`$ pairs can have height below $`N^{2.702}`$, contrary to [return pairs](../return-pairs/README.md#1-statement). This argument avoids clearing denominators in relations of unbounded length.

Now $`H\le N^{10}`$. To handle $`g`$, define the **value denominator**

```math
d_v=g/\gcd(v,g)\le D.
```

For each prime $`p\mid g`$ let $`e_p`$ be the largest positive exponent $`e`$ with $`p^e\mid d_v`$ on at least $`N/3`$ labels, or zero if there is none. Then

```math
L=\prod_{p\mid g} p^{e_p}\ \mid\ g,\qquad
\log L\le \frac3N\sum_{v\in V}\log d_v\le3\log D.
```

For each $`p\mid g`$ fewer than $`N/3`$ labels fail divisibility by $`p^{\nu_p(g)-e_p}`$. Apply [simultaneous divisors](../tight-divisor/README.md#1-any-divergent-bound-on-the-loss) to these individual conditions, of least common multiple $`Q=g/L`$. Take $`E_N=N^{o(1)}`$ eventually divisible by each fixed positive integer, for example $`\lceil\log\log N\rceil!`$. Keeping only the multiples of $`G=Q/\gcd(Q,E_N)`$ still gives an almost cover. Divide them all by $`G`$. This keeps the same rows and $`H`$, with new common factor $`g/G\le LE_N=N^{o(1)}`$ and polynomial labels. No bound on the least common multiple of the **row** denominators follows from this step or is needed.

## 3. Conditional inputs in the reduced plane

We verify the substitutions in [the long-axis proof](../planar-axis/README.md#2-passage-to-the-planar-laws). Continue with the almost cover of §2, preserving the parameter $`N`$. By [the rational pair cuts](centered.md#1-splitting-by-denominators), apart from $`o(N^2)`$ pairs its reduced pair heights are at least $`N^{1+\epsilon/2}`$. Use the minimal almost-covering prefix and the split into sparse $`W`$ and the structural parts $`S`$ of that proof. On $`W`$ one has $`E_+(W)=o(N^3)`$. The structural parts are in progressions of bounded rank and volume $`O(N)`$ at each fixed finite stage. Every positive-density layer can be lifted by [the rational lifting argument](transfer.md#1-lifting-a-presentation). For a merged system first take just the offset subgroup generated by its positive-density layers.

The lifting persists on the finite subsystems used with coefficient observations and fixed dilations. Indeed [merging and transformations](../planar-moments/embedding.md#3-merging-and-transformations) use only bounded horizontal maps, fixed-denominator changes of indices and fixed linear combinations of finitely many offsets. The rows remain bounded in fixed enlargements with individual subpower denominators. Equality of bounded combinations of labels is equality on the rational rows by the kernel bound of §2. Simultaneous clearing of the fixed denominators in the speed presentations preserves the laws by time scaling. Any fixed finite union of fixed positive integer dilates of $`W`$ is still shifted and sparse by the Fourier triangle inequality. We may omit the zero layer in horizontal dimension one by the pair heights, since any such selection is on a grid of length $`O(N)`$.

Here are the conditional and mixed estimates used in the proof.

1. The [unmarked sparse pair calculation](transfer.md#4-identifying-the-limit) holds jointly on any finite noncomparable system of these lifted presentations. Indeed its [prime argument](../joint-moments/prime.md) allows the whole system. The additional narrow-window bound is needed on each individual factor and on its offset replacements, all with the lift just verified. It follows from [Theorem 1](README.md#2-centered-estimate) with two shifted sparse labels and a third label in a fixed enlarged window. The same theorem gives the sparse factorial bound and uniform integrability at fixed dilates. The centered sparse conditional first moment uses [External](../progressions/external.md) and [its affine extension](../polynomial-marks/plane.md).
2. The [coefficient and pair-of-marks arguments](../pair-sparse/planar.md#2-conditional-moments-before-imposing-the-joint-mark) now apply. Their unmarked base case, centered blocks and additional-window bound are exactly those in item 1. In the [prescribed residue calculation](../pair-sparse/residues.md#1-pair-means) the polynomial labels and the pair height bound absorb the subpower divisor costs, including on the fixed dilates. Thus the enlarged observations retain the sparse conditional first and pair moments, and the additional horizontal marks at two eligible columns retain the sparse first moment. Use the shifts, dilations and comparison from that argument with these inputs. None of the prime calculations requires a common denominator for the rational rows.
3. For two sparse positions and a raw structural selection use [Theorem 2](README.md#3-mixed-estimate) on each layer. For structural elections use the [weighted formulas](../line-probabilities/finite.md#3-the-two-weighted-formulas). Each fixed numerator divisibility test is a change of time giving a fixed dilation of the sparse list. The same raw estimate applies, and on the full bounding structural count it supplies the integrable majorant in the limiting law. With just one sparse position and two independent structural columns use item 2 and the structural pair intensity there. The proportional case uses only the first moment with one marked column. The compact exhaustions and finite ratio approximations of [the mixed calculations](../planar-moments/mixed.md#5-identifying-the-limit) hold with these inputs. In particular the ordered structural pair calculation at different centers uses the pair height bound when at least one row is shifted. All selected labels here are shifted.

These checks apply to bounded error intervals varying by label, internal elections and the changes by fixed dilations, with common time modulo $`N!`$ at fixed levels.

## 4. Completing the argument

Let $`X`$ count sparse winners. In the limiting law write $`m=\mathbb E X`$, $`w=\lim 2|W|/N`$ and let $`t`$ be the sum of structural winning means across the separate classes. Then

```math
1\le m\le w\le2-t,\qquad t\ge 5/9,\qquad
\mathbb E (X)_3\le w^3-6(m-1)(w-m).
```

The last estimate follows from [restoration](centered.md#4-restoring-hits) by increasing the cap in the limit. For the first lower bound use [the sparse dilation proof](../planar-moments/consequences.md#2-the-sparse-lower-bound) with item 1 of §3 above, also on finite unions of copies. For the structural lower bound use [the two displacements](../planar-moments/consequences.md#4-the-structural-lower-bound) with the same cubic estimate and items 1–3. The structural election in the full structural list has no larger mean than the sum across classes. Speed tightness there uses just the minimal prefix, negligible proportions of pairs at each bounded multiple of $`N`$ and absence of a positive proportion in any grid of length $`O(N)`$.

Finally [the shifted inputs and price inequalities](../planar-axis/README.md#3-conditional-and-shifted-inputs) use exactly these inequalities and items 1–3, including their versions at a fixed finite mesh of times with bounded scaled velocities. Tightness, the elections on each line, the integrability on exhaustion and the structural angular costs are unchanged. In particular the structural displacement at a positive-density layer remains a bounded affine function of its horizontal position by the same slab argument. The [strict inequality](../return-pairs/README.md#4-exact-checks) gives the contradiction. This proves the theorem.
