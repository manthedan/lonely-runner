# Projection tests on long blocks

[Main results and proof index](README.md)

Use [the current graph and size exponents](classes.md#1-records-and-the-next-graph). The graphs here are dense. All block sizes are fixed, taken sufficiently large before $`N\to\infty`$. A local list is a bounded list of nonzero homogeneous rational equations of bounded degree and polynomial coefficient height, using row labels and the earlier projective class of the slopes modulo the product $`P`$ of the primes used so far. On its active support a selected equation vanishes with all participating partial derivatives nonzero. The support has size at least two since the slopes are nonzero.

## 1. Ordinary tests

Use [the modular preparation](../dense-shift/modular.md#2-changes-to-the-local-estimates), which we recall here. For $`k`$ slots and earlier modulus $`P`$, put

```math
\begin{aligned}
  b_k&=\frac{\sum_{i=0}^k(-1)^i\binom ki(k/2-i)_+^{k-1}}{(k-1)!},\qquad
    W_k=\frac{k-1/b_k}{2},\\
  x_*&=\nu+[P],\qquad
    F(k,c,A)=\frac{k-(2+c)A}{W_k-A}.
\end{aligned}
```

Use [the modular determinant](../modular-lifts/determinant.md#2-perturbing-the-fractions), with $`x=\mu+[P]=x_*+2e`$, width $`D`$ even and sufficiently large, and $`n`$ the central monomial count. For $`\ell`$ omissions take $`c>0`$ with $`\ell c\le a`$ and the short-vector cutoff $`\delta<c`$ sufficiently close to $`c`$. On a good collection it gives

```math
xw\le kDn E/2+(x-E-\delta)J
  \le kDn(1+e/2)+(x-2-e-\delta)J,
```

where $`w/(Dn)\to W_k`$ and $`J`$ sums the dimensions of the positive-order vanishing spaces. The second inequality uses $`E\le2+e`$ and $`J\le kDn/2`$. At every test below $`W_k>A`$, $`2W_k>k/2+A`$ and $`F(k,c,A)>2+c`$. Thus

```math
x_*>F(k,c,A)\quad\Longrightarrow\quad J>(A+\eta)Dn \tag{2}
```

for some fixed $`\eta>0`$ at sufficiently large fixed width, by comparing at $`J=ADn`$ and using the strict coefficient inequality for $`e`$.

For the following ordinary bounds $`A`$, the test gives an active equation on at most $`k-\ell`$ slots on every sufficiently long fixed block after the initial packing exclusions.

| $`k`$ | $`\ell`$ | $`A`$ |
| --- | --- | --- |
| 9 | 2 | $`4062817/12000000`$ |
| 9 | 3 | $`A_9=5078021051/8064000000`$ |
| 8 | 3 | $`A_8=90810695595467/129884160000000`$ |
| 7 | 3 | $`A_7=92720237/118681920`$ |

Indeed use [the long-block argument](../three-omissions/modular.md#1-the-local-equations) with $`\ell\delta<a`$. At a fixed column the signed product labels have subpower multiplicity since the numerator and denominator divide their product and row labels are distinct residues. This supplies the packing exclusions for the removed columns. The homogeneous good case uses [the one-word bounds](../dense-shift/slices.md#1-three-bounds), with the [nine-slot three-omission bound](../three-omissions/clipping.md#1-clipping-and-the-constants) for the second row. These bound $`J/(Dn)`$ from above by $`A+o_{D\to\infty}(1)`$ unless the required support is found. This contradicts (2).

## 2. Tests with prior equations

We will need two further bounds, each using a list of prior equations on one more slot than the desired support. Take $`a\ge1`$. With $`d`$ free positions use the following parameters.

| $`d`$ | $`k`$ | $`\ell=k-d`$ | $`c`$ | $`A`$ |
| --- | --- | --- | --- | --- |
| 6 | 10 | 4 | $`0.249999`$ | $`0.8375`$ |
| 5 | 8 | 3 | $`1/3`$ | $`0.631`$ |

Suppose $`x_*>F(k,c,A)`$ and on every $`d+1`$ of a sufficiently long block we have an irreducible active full-support equation. Their degree and coefficient height bounds are independent of this length. They can use earlier classes and other row labels in their lists as specified in the application.

On a subset of sufficiently large fixed size, combine the $`d+1`$ equations and the good or removed systems on the $`k`$-tuples. Include the following tests for a success on at most $`d`$ positions.

* If a nonzero combination of the transformed gradients is supported on at most $`d`$ positions, take [the projected equation](../branches/normals.md#1-a-criterion-for-a-projected-equation) there. The gradient diagonal is common on overlapping positions, namely the inverse squares of the reduced denominators.
* On every subblock of size at least $`k`$ with all $`k`$-tuples good, impose the $`d+1`$ equations and all the vanishing systems on its $`k`$-tuples. If [specialization](../tangent-rank/local.md#3-a-specialization-fact) does not extend algebraically independent values at its first $`d`$ slots, take the projected equation on those slots.

Include every bounded choice of the systems in these lists. Apply [active reduction](../jet-height/nested.md#2-preparing-a-list-of-equations) and factorization. We may use an irreducible factor over the rationals since at an active zero precisely one factor vanishes simply with proportional gradient.

At a failure the kernel orthogonal to the transformed gradients projects onto every $`d`$ positions. Its dimension is exactly $`d`$, by the $`d+1`$ equations using the first $`d`$ positions and each further one. It contains the vector of product labels by homogeneity. A basis with identity on the first $`d`$ positions has polynomial height with exponent independent of the block length, by those same gradients. Color the $`k`$-tuples by removal or goodness, with leading exponent sets in the good case, and the $`d+1`$-tuples by the ordered individual degrees. A sufficiently long homogeneous removed block is excluded by [packing](../branches/packing.md) with rank $`d`$ since $`\ell\delta<a`$. This leaves a sufficiently long homogeneous block with every $`k`$-tuple good.

The joint system extends algebraically independent values in the first $`d`$ positions because the second test failed. Every $`d`$ are independent by [single replacement](../dense-endpoint/triples.md#3-equations-on-seven-coordinates) using the irreducible $`d+1`$ equations. Thus (2) and the [ten-slot bound](../dense-shift/diameters.md) for $`d=6`$ or [eight-slot bound](eight.md) for $`d=5`$ show that the prior equations on the resulting block are **multiaffine**. These are equations from the original lists, even when the proof of multiaffinity used additional residue information.

## 3. Fixed blocks and recovery

We recall the conventions from [dense recovery](../dense-shift/triples.md#2-six-slot-nonconcentration). Start with enough ordered row positions for a full count, by the power mean. Impose the packing exclusions on every required fixed-size subtuple before choosing primes. Each costs a fixed power saving at a column, and counting the other positions trivially preserves that saving. Choose each new prime by averaging at its scheduled exponent to preserve a full count. Require units at the new prime for the anchor modulus, earlier primes, the numerators and denominators at every position in use and the nonzero partial values used in recovery. Include the possible lists made with the actual earlier classes. All these requirements exclude only boundedly many primes per incidence by polynomial height. After a later test one may need to return to an earlier prime, but only with the equations whose partials were tested when it was chosen.

For an ordinary test, or after coloring subsets by one chosen success pattern or failure in Section 2, use finite Ramsey to get an arbitrarily long fixed homogeneous block. Fix choices of positions and patterns at bounded cost. Thus on a full count the Section 2 test gives either success with the same support pattern on every subset of the prescribed size, or a failure as above on some subset, with multiaffine prior equations on a sufficiently long subblock. All lengths are chosen from the last use backwards. In particular the initial length for a given fixed local test is taken large only after its degree and coefficient bounds are fixed.

For a support of size $`s`$, [sliding](../tangent-rank/sliding.md#4-recording-and-recovering-residues) over one common pattern recovers an arbitrarily long fixed union with $`s-2`$ recorded residues. On an initial support normalize by one slot and solve for another, using the active derivative to ensure the univariate equation is nonzero modulo the prime. Try all bounded lists and discard identically zero specializations. Then change one participating position at a time. Alternatively, on a sufficiently spaced subblock **every** $`s`$ slots carry an equation of this kind. Indeed leave at least the test subset size of unused slots in each gap, including the ends, and complete each $`s`$-tuple with fillers to the prescribed pattern.

Choose the missing and reference positions on the final support. At each earlier stage recover first a support containing the missing position by omitting that normalized slope from the record. Once the union is recovered we can change normalization to the final reference. Retain every original row label, including fillers for forming earlier lists. Fresh lists using a previous prime require the class only on positions already recovered there. All actual records use just fixed ratios among the nonmissing labels and are unique at the column. Bounded root choices followed by the Chinese remainder theorem give the required recovery. These are the [projective records](classes.md#1-records-and-the-next-graph).
