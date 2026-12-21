# Abelian marks and two doubled invariant factors

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Write $`C_n=\mathbb Z/n\mathbb Z`$ and let $`D(G)`$ be the minimum length forcing a nonempty zero-sum subsequence in every list over a finite abelian group $`G`$. Positions may repeat the same group element.

**Theorem 1.** As $`n`$ tends to infinity through arbitrary positive integers,

```math
\boxed{\displaystyle D(C_n\oplus C_{2n}\oplus C_{2n})=5n-2+o(n).}
```

More generally, for every $`\epsilon>0`$ and every sufficiently large $`n`$, every list of length above $`(5+\epsilon)n`$ in any abelian extension

```math
0\longrightarrow C_2^2\longrightarrow G
  \longrightarrow C_n^3\longrightarrow 0
```

has a nonempty zero sum. The three standard generators of the displayed direct sum, used respectively $`n-1,2n-1,2n-1`$ times, give the lower bound.

The [proof for the four-element kernel](klein.md) uses the [cyclic selection theorem](../cyclic-selection/) and the [projection method for arbitrary moduli](../uniform-count/). A reduction to a lattice polytope with at most eight vertices leaves one possible obstruction on a boundary face. The vertices would have to form two unimodular parallelograms in adjacent parallel planes. A slice of the box at height two gives an interior selection of the required color.

## 1. A uniform count for abelian groups

**Theorem 2.** For every $`\epsilon>0`$ and every sufficiently large $`n`$ in terms of $`\epsilon`$ alone, consider an exact sequence of abelian groups

```math
0\longrightarrow M\longrightarrow G\longrightarrow C_n^3
  \longrightarrow0
```

and any integer $`1\le m\le |M|`$. For a list over $`G`$ of length greater than $`(m+2+\epsilon)n`$, the nonempty subset sums that belong to $`M`$ include zero or have at least $`m`$ distinct values.

Here $`M`$ may even be infinite. The leading constant for this class is sharp by the [cyclic examples](../uniform-count/README.md#1-counting-the-sums-that-land-in-a-cyclic-subgroup). The count alone at $`M=C_2^2`$ and $`m=4`$ gives the leading constant six for forcing zero. Theorem 1 achieves five by using $`D(C_2^2)=3`$ in a separate argument.

The [proof for arbitrary abelian marks](abelian.md) controls the extra kernel in the projection by choosing disjoint exchanges until their possible shifts stop increasing the number of sums. The remaining differences above vector zero all lie in the same subgroup of order below $`m`$.

## 2. Exact lattice statements

Let $`v_i`$ be a finite list of nonzero columns in a lattice $`\Gamma`$ of rank $`1\le r\le3`$ and assign positive real weights $`\lambda_i`$. Put $`L=\sum_i\lambda_i`$.

* **Translated boxes.** Assume the weight on each proper linear subspace is at most its dimension. For any surjection $`\chi:\Gamma\to M`$, the lattice points in every translate of $`\sum_i(0,\lambda_i)v_i`$ have at least $`m`$ different images if $`1\le m\le|M|`$ and $`L>r+m-1`$.
* **Supported selections.** Assume the columns generate $`\Gamma`$ and give them arbitrary marks $`c_i\in M`$. Use counts $`0\le t_i<\lambda_i`$, not all zero, and integers $`z_i`$ satisfying $`\sum_i t_i v_i=\sum_i z_i v_i`$ with $`z_i=0`$ whenever $`t_i=0`$. The mark is $`\sum_i z_i c_i`$. If $`1\le m\le |M|`$ and $`L>r+m-1`$, the attainable marks include zero or number at least $`m`$, with no subspace caps.
* **Supported zero for two parities.** For $`M=C_2^2`$ a supported zero occurs already at $`L>r+2`$. For $`r=2,3`$ equality does not suffice. Give the first two basis vectors independent marks of order two and weights two. Give the remaining vector, when present, mark zero and weight one.

The first two assertions extend the [translated cyclic count](../cyclic-colors/) and [supported cyclic count](../cyclic-selection/). Their sharp examples apply here too.

## 3. A restriction for general unequal invariant factors

The [rank-two extension lemma](affine-extenders.md) uses the classification of maximal minimal zero-sum sequences in rank two. Let $`K=C_s\oplus C_{st}`$ with $`s\ge2`$ and $`t\ge1`$. If $`B`$ is a zero-sum-free list over $`K`$ with $`D(K)-2`$ entries, all possible last terms $`x`$ keeping $`B,x`$ zero-sum-free lie in one fiber of a surjection onto $`C_s`$, of value one. In particular $`B`$ has at least $`(s-1)st-1`$ distinct nonempty subset sums, and this minimum is attained.

In an extension of $`C_n^3`$ by $`K`$, the lemma together with the uniform cyclic count forces a zero sum above $`(D(K)+2+\epsilon)n`$ if there are $`D(K)-2`$ disjoint vector zeros using at most $`(D(K)-2+\epsilon/2)n`$ positions. This restriction on possible counterexamples is uniform in $`s,t`$. A general theorem at this length for all unequal invariant factors remains open here.

## 4. Finite checks

Run in this directory with standard Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_abelian.py
python3 -IB check_extenders.py
python3 -IB check_klein.py
```

* [Abelian kernels](check_abelian.py) checks 2,174 pairs and 14,651 triples of character annihilators, including 217 covers, and tests 65,191 shifts of optional sums. It also enumerates 207,020 states and 6,696,092 one-term extensions for 102 lists of defining relations with a vector basis among the terms.
* [Rank-two extensions](check_extenders.py) enumerates 1,866 final sets of sums for thirteen groups. Of the 1,855 admitting a last term, 105 attain the whole fiber.
* [Parallel planes](check_klein.py) tests 6,188 quadruples of weights at 24,752 corners and 30,940 further points of the height-two slice. It verifies the parity and overlap cases for 1,768 unimodular bases and the eight parameter cases of the subgroup inequalities.

The proofs are independent of these computations. No general exact finite upper bound follows from the examples.
