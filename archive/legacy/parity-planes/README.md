# Forced concentration and gaps at cofactor two

**AI-assisted research preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Take $`4p-2`$ terms $`(x_i,c_i)`$ in $`G=\mathbb F_p^3\oplus C_2`$ with $`p`$ a large odd prime. We call $`x_i`$ the projection and $`c_i`$ the mark. A term is odd if $`c_i=1`$. A zero sum uses a nonempty subset of indexed positions and must vanish in both components.

**Main result.** There are absolute $`\epsilon>0`$ and $`p_0`$ such that for $`p>p_0`$, a zero sum exists if **any** of the following holds.

* Three distinct projections each occur at least $`(1-\epsilon)p`$ times, with arbitrary marks.
* An odd term and an even term each occur at least $`(1-\epsilon)p`$ times.
* A plane through the origin contains at least $`(3-\epsilon)p`$ projections.
* An affine plane avoiding zero contains at least $`(3-\epsilon)p`$ odd projections.
* The number of odd positions lies outside $`((2+\epsilon)p,(4-\epsilon)p)`$.

We can take the minimum of the constants from the separate arguments. We give no effective value. Moreover, if two distinct projections each occur at least $`(1-\epsilon)p`$ times in a zero-sum-free tuple, **all** the positions over those projections have to be odd.

There is a competing concentration constraint. Write $`m`$ for the number of odd positions. In a hypothetical counterexample a unique affine plane $`L=1`$ contains more than $`p+m/2`$ of them. Write $`M`$ for that count. Thus the mass on one plane would have to stay strictly between two and three in units of $`p`$, bounded away from both endpoints. The upper gap gives the dense-mark assertion above since $`m<2(M-p)`$. The sparse end uses the [earlier sparse-marks theorem](../fixed-cofactor/sparse-marks.md).

The Davenport constant $`D(G)`$ is the least length guaranteeing a zero sum. As $`G\simeq C_p^2\oplus C_{2p}`$, taking one fewer copy than the order of each cyclic generator gives a zero-sum-free tuple of length $`4p-3`$. The unrestricted equality $`D(G)=4p-2`$ remains unresolved here. Compare [the earlier three full basis stocks result](../fixed-cofactor/) and [the large-cofactor theorem](../rank-three/). We make no priority claim.

## 1. Proof map

A stock is a collection of indexed copies. The asymptotic arguments use sequences of counterexamples along primes tending to infinity, passing to subsequences as needed. A stock of size $`p-o(p)`$ is called near-full. Brackets $`[a]_p`$ denote the representative in $`[0,p-1]`$. All positions are counted with multiplicities.

1. [Elementary reductions](tools.md) gives the length interval for a projected zero, a short proof of cancellation along mixed rows, and the cyclic concentration lemma.
2. [Four near-full projections](four.md) uses a Fourier comparison on the unique relation of four projected vectors. In the two remaining families, [Theorem A](four-stocks.md) and [Theorem B](symmetric.md) compare two integer alternating sums. A reciprocal polynomial forces a central coefficient to vanish. This part is independent of flag stability.
3. [Phase tools](phases.md) separates rational coordinates from freely variable phases and treats choices of a prescribed number of positions. [Theorem D](plane.md) uses these tools and four-stock cancellation to exclude nearly three rows in a plane through zero.
4. [Theorems G and H](three.md) treat three near-full projections. In G the stocks are odd. Matching the jumps in the three correction counts leads to an integer weight for the projected zeros. H allows arbitrary marks and uses the sparse-marks theorem.
5. [Theorem E](affine.md) forces the affine plane via sign changes in a group algebra and a packing argument. [Theorem F](cubic.md) forces an additional concentration on a line or a plane curve. Both are independent of asymptotic stability.
6. [Theorem I](affine-gap.md) proves the upper gap on the forced plane. It uses D, H and the [open selection lemma](pointed.md) for a rank-two lattice. Together E and I imply the upper bound for the number of odd positions.
7. [Theorem J and its corollary](mixed-pair.md) treat a pair of large stocks of different orders and the marks on any two near-full projections. They use [phases with an exact scalar equation](conditional-phases.md). The proof tests the resulting arrangement one lattice layer at a time.

The principal external input is [Gao, Geroldinger, Wang and Zeng, v5, Theorem 5.9](https://arxiv.org/pdf/2611.24775v5#page=27). For fixed rank $`r`$, a sequence of zero-sum-free lists in $`\mathbb F_p^r`$ with length divided by $`p`$ tending to $`r`$ has, along a subsequence, an ordered basis with $`p+o(p)`$ terms in each row $`e_i+\langle e_1,\ldots,e_{i-1}\rangle`$. See also their [definition of the rows](https://arxiv.org/pdf/2611.24775v5#page=18) and [finite lattice selection theorem](https://arxiv.org/pdf/2611.24775v5#page=6). We use flag stability as cited. The conclusions depending on them inherit that dependency.

## 2. Finite checks

Run with Python 3.10 or newer from this directory.

```sh
python3 -IB check.py
python3 -IB check_carries.py
python3 -IB check_finite.py
python3 -IB check_transfer.py
python3 -IB check_layers.py
```

* [Integer sums, relations and sign products](check.py) includes 200 randomized integer sums, 12,391 four-coefficient relation tests and 2,310 determinant tests.
* [Carries and reciprocal series](check_carries.py) checks both endpoint conventions, 2,400 reciprocal series and the center parity identities.
* [Affine constraints and geometry](check_finite.py) includes exact tests of 2,400 rank-two open selections and leading determinant spans of dimensions 7, 18 and 34.
* [Transfer from lattice points](check_transfer.py) tests 800 general lifts and 4,624 collinear lifts.
* [Layers and slices](check_layers.py) tests the residue restriction at the final layer, the negative-center argument in I, the slice averages and the restricted sums of packets.

These scripts test finite identities and examples. The arguments for sufficiently large primes are written proofs, open to independent review. The [repository license](../../../LICENSE) covers original code only.
