# Marked encounters on two grids of unequal steps

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Two of the speeds in a triple come from grids of near-linear length. The third list can be an arbitrary subset of a speed band comparable to the faster grid, subject to gcd conditions. Our bound allows the slower grid to have step one after dividing out a common factor.

## 1. Statement

At each of three positions take a list of at most $`N`$ distinct positive integers $`w`$. A hit at a uniform time $`t`$ modulo one means $`N(wt-n)\in I_w`$ for an integer $`n`$, where $`I_w\subseteq[-C_0,C_0]`$ is an arbitrary interval and $`C_0`$ is fixed. Use the center $`n/w`$ on a common real lift of time and give each hit a mark $`p_w((w,n))\in[0,1]`$ nonincreasing in the divisibility order of the gcd. The marks and intervals can depend on the position. Write

```math
\mu(U)=\frac1N\sum_{w\in U}|I_w|\,
\mathbb E_{n\bmod w}p_w((w,n))
```

for a sublist $`U`$ in one position.

Use nonnegative measurable scores on ordered triples of hits, bounded by the product of the marks and zero unless the three centers are distinct. At any two positions and any two labels in them require the sum of scores over the remaining position to be bounded pointwise by a fixed constant. Scores may depend on other hits. Assume uniform integrability of the total score.

**Theorem.** Fix $`0<\delta<1/2`$. Take $`N^{o(1)}`$ pairwise disjoint products of three sublists $`U_1\times U_2\times U_3`$. For each product suppose there are positive integers $`G,b,c`$ and a real $`H`$ with

```math
\begin{gathered}
N^\delta\le H\le N,\quad b=H N^{o(1)},\quad
1\le c\le H N^{-\delta},\quad (b,c)=N^{o(1)},\\
U_1=G Z,\qquad z=NH N^{o(1)},\qquad
(z,bc)=N^{o(1)}\quad (z\in Z),\\
U_2\subseteq G b[1,N^{1+o(1)}],\qquad
U_3\subseteq G c[1,N^{1+o(1)}].
\end{gathered}\tag{1}
```

All subpower bounds are uniform. There is no upper bound on $`G`$. Then the expected total score on these products is

```math
\le\sum_{U_1\times U_2\times U_3}
\mu(U_1)\mu(U_2)\mu(U_3)+o(1).
```

If all $`G=1`$, the uniform integrability hypothesis may be dropped.

Two extensions of the [comparable-step argument](../interior-lifts/README.md) are important here. We control a [fourth trace](tensor.md#3-a-fourth-trace-with-one-short-side) by averaging over a small real displacement in addition to two finite residue variables. This restricts the length of one increment in the resulting [product rectangles](inverse.md#1-the-count). In their analysis, the missing part of one large modulus is replaced by a constraint on locations on the real line. The corresponding [four-cycle argument](cycles.md) bounds a lattice determinant by confining scale vectors to a narrow tube.

## 2. Extracting the large grids

We reduce to the additional condition, for fixed $`\epsilon>0`$ in every product,

```math
\#\{z\in Z:z\in a[1,N^{1+\epsilon}]\}\le N^{1-\epsilon}
  \qquad (a\in\mathbb N). \tag{2}
```

Repeatedly remove from each first list the entire remaining intersection with any grid violating (2). There are at most $`N^\epsilon`$ removals per list. Every extracted step $`a`$ satisfies

```math
H N^{-\epsilon-o(1)}\le a\le H N^{\epsilon+o(1)},\qquad
(a,bc)=N^{o(1)}.
```

Use the lower speed bound and the index bound for the first inequality, the upper speed bound and the number of extracted indices for the second.

Apply the result with (2) to the remaining products, retaining the original marks and scores. Once proved for each fixed $`\epsilon`$, we can let $`\epsilon`$ decrease to zero sufficiently slowly that the summed error still vanishes. The extracted pieces then give subpower many disjoint products of three grids with at least two steps of size $`H N^{o(1)}`$ and pair gcds $`N^{o(1)}`$. For every fixed small $`\eta>0`$ the [intermediate three-step theorem](../triangle-lifts/README.md#1-product-upper-bound) applies to products with $`H\le N^{1-\eta}`$. Let $`\eta`$ decrease sufficiently slowly and use the [endpoint theorem](../endpoint-lifts/README.md#1-product-upper-bound) on the remaining products where $`H=N^{1+o(1)}`$. The products of the means add as required.

## 3. Transfer from the tensor estimate

We prove the assertion under (2). Follow the [prime window](../interior-lifts/README.md#3-the-prime-window) and [projection and comparison](../interior-lifts/README.md#4-projection-and-comparison) for comparable steps. We verify the size requirements at each use, since the slower step no longer has a power lower bound.

1. Truncate the two grid indices and split into dyadic bands as in the [pair bound and common division](../triangle-lifts/hits.md#1-preparations-and-a-pair-bound). The indices $`u,v`$ now have size $`N^{1+o(1)}`$. The truncation costs $`o(1)`$ by the cap and the uniform $`O(N^{-2})`$ bound for a pair of distinct-center hits. Removing the common factor $`G_0`$ there leaves $`h z,h b u,h c v`$ with $`h=G/G_0=N^{o(1)}`$. Uniform integrability is used only when excluding a rare event at small prime powers in this step. If $`G=1`$ throughout there is no such exclusion.
2. Impose an upper bound $`N^{o(1)}`$ on each pair gcd after this common division, as in the cited argument. For the grid pair this uses only $`(b,c)=N^{o(1)}`$ and the index bounds. At a pair involving $`z`$, a large gcd requires a large divisor of $`z`$ to divide the other index up to the loss $`(z,bc)`$. Both estimates are by divisor counting and the pair cap. In particular the quantity
   $`R=\max(w_2,w_3)/(N(w_2,w_3))`$
   is at least $`H N^{-o(1)}`$ using **position two alone** in the numerator.
3. Use a common subpower $`B_0\to\infty`$ dominating all losses so far, the number of products, $`\log N`$ and the largest divisor count through $`N^{10}`$. With $`D_*=N^{o(1)}`$ so large that $`B_0=D_*^{o(1)}`$, use primes $`D_*\le\pi\le D_*^A`$ for large fixed $`A>1`$, excluding primes dividing any $`hbc`$. The sum $`L`$ of the retained reciprocals tends to $`\log A`$. Apply the [pair weighting](../triangle-lifts/hits.md#2-prime-weighting-on-one-opposite-pair) to the normalized displacement of the two grid labels. The variance argument needs $`D_*^{2A}/R=o(1)`$, now verified. The positive deficit of the weight $`L^{-1}\sum_{\pi\mid d}1`$ on the displacement $`d`$ costs $`O(1/\sqrt L)+o(1)`$ over the full family by the common pair cap.
4. The [projection](../triangle-lifts/hits.md#3-projection-to-bounded-heights) preserves single means and bounds the lifted marks by a uniform $`1+o(1)`$ times the product of projected marks. In the [divisor expansion](../triangle-lifts/hits.md#4-divisor-expansion) use the bound $`B_0`$ from step 3 above, omitting the old requirement to dominate $`H/(hc)`$. Only the faster grid is needed for the lower bound on the norm in step 5. The grid steps and indices change by factors $`B_0^{O(1)}`$, and the first list changes by a fixed rational multiple in each term with numerator and denominator at most $`B_0^{O(1)}`$. The first labels still have size $`NH`$ up to these factors. The new slower step is at most $`H`$ since $`c\le H N^{-\delta}`$. The required step and first-label gcd bounds persist. If $`(\alpha/\beta)z\in a[1,N^{1+\epsilon/2}]`$, then $`z`$ lies on the grid of step $`\beta a/(\alpha,\beta a)`$ with indices in the same range. Thus (2) persists with exponent $`\epsilon/2`$. The primes in use survive the small modifications.
5. Apply the [tensor proposition](tensor.md#1-proposition) on each dyadic band $`[D,2D]`$ of the prime window, with weights $`1/L`$ on the selected primes. Use the original $`H`$. The power savings in $`D`$ absorb all losses polynomial in $`B_0`$ by subsequence contradiction. The continuum coefficients sum to one. In the [geometric comparison](../triangle-lifts/hits.md#5-geometry-and-errors), the vector of adjusted speeds divided by $`NH`$ has norm between $`B_0^{-O(1)}`$ and $`B_0^{O(1)}`$ because of the second position. Hence the kernel, its first derivatives and support sizes have polynomial bounds in $`B_0`$. As in the comparable-step proof, use a smooth tensor majorant of the support first, then a mesh of size $`B_0^{-K}`$ for sufficiently large fixed $`K`$. This makes the summed approximation error negligible on both sides. The Jacobian computation therefore gives the products of the original means.

The full sum of the products of means is bounded by disjointness, absorbing the uniform projection error. Taking the upper limit and then $`A\to\infty`$ proves the assertion.

## 4. Checks

Run `python3 -IB check.py` in this directory. The [finite checks](check.py) test the lift identity with displacement, the localization of the fourth trace, the mixed-coordinate constraints and the divisor calculations. They supplement the asymptotic arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
