# A six-term progression and lifts from order 25

**AI-assisted computational preprint for independent review, 16 December 2026.**

Let $`G`$ be cyclic of order a power of five, with a subset $`E`$ of allowed sums. The [finite test](../../README.md#a-finite-question) accepts the law of mass $`3/11`$ on multiples of five, uniformly there and uniformly on units, under either of the following conditions.

1. There are $`z\equiv0\pmod5`$ and a unit $`h`$ with $`z+[-2,3]h\subseteq E`$.
2. $`|G|=25M`$, and the omissions $`G\setminus E`$ are concentrated in a choice of eight or nine residue classes modulo 25 in one of these ways.
   * Outside nine selected classes there are fewer than $`M`$ omissions, and at most four of the nine classes have any one given residue modulo five.
   * Outside eight selected classes there are fewer than $`3M/2`$ omissions, and at most three of the eight classes have any one given residue modulo five.

The selected classes themselves may have arbitrary occupancy. In particular, the second condition with nine classes applies to all $`E`$ of density above $`3/5`$ meeting every residue modulo five and omitting nine entire classes modulo 25.

## The progression

Use the [finite history argument](../history.md), with one term only. Normalize the labels so that $`h\equiv1`$ by multiplying through by a unit. Put $`q=z+h`$, $`I=[-2,2]\cap\mathbb Z`$, and measure the usual words

```math
a_i={\mathbf{1}}_A(x+ih),\qquad b_j={\mathbf{1}}_B(q-x-jh)
```

at each $`x\equiv r\pmod5`$. Mark the pairs with both bits one, $`i-j\in[-3,2]`$, and $`(r+i,1-r-j)\ne(0,0)`$ modulo five. Their sums are in $`E`$ by the hypothesis. Also mark every occupied double in the pure bins.

Take one past and one future symbol in addition to the present symbol, with shifts $`-1,0,1`$. The four step symbols and the context arcs are exactly as in the history argument. Take point weights $`v_0=3/2`$, $`v_1=\cdots=v_4=1`$. Average over phases by the sum of the five uniform conditional integrals. On each arc check the history inequality with local expression

```math
\ell=v_r(a_0-1)+v_{1-r}b_0.
```

The averaged expression is $`L`$. At terminal arcs the nonnegative difference prices $`d_{r,j}`$ sum to $`v_s`$ over all $`(r,j)`$ with $`1-2r-j\equiv s\pmod5`$. Thus the usual transfer and path telescoping apply unchanged.

The [integer replay](check_six.py) checks all 245,760 word inequalities, at 22 contexts and 48 arcs, along with monotonicity and the exact normalizations. The [certificate](six.gz) has denominator $`10^{11}`$ and the same order as the history tables with one term. It includes two vectors of local coefficients and one additive constant per arc, checked to equal $`v,v,0`$. All inequalities are verified using integers.

## Concentration of the omissions

Consider two configurations modulo 25 with $`z\equiv0`$ and $`h`$ a unit.

```math
z+[-2,3]h,\qquad z+\{-1,1,2,3,4\}h.
```

The second is the [unit configuration](../unit-history.md). The [exhaustive check](cells.cpp) builds the 200 choices, using $`q=z+h`$, and verifies the following facts.

* For all 2,018,750 choices of nine exclusions meeting each first class at most four times, some configuration avoids the exclusions.
* For all 955,000 choices of eight exclusions meeting each first class at most three times, two configurations avoid the exclusions and overlap in at most one point.

In the second case choose a third configuration avoiding the exclusions and any common point of the first two. Such a choice exists by the first check, adding an arbitrary further exclusion if the intersection is empty. Thus no point belongs to all three configurations. Weight each residue modulo 25 by the number of omissions in its class, divided by $`M`$. In the nine-exclusion case the chosen configuration has total weight less than one. In the eight-exclusion case the three configurations have total weight less than $`2\cdot3/2=3`$, so one has weight less than one.

For that configuration, lift $`z,h`$ uniformly and independently. Every term is uniform in its class modulo 25, and these classes are distinct. The union bound gives a simultaneous lift into $`E`$. Applying the progression result or the unit result finishes the proof.

## Replay

```sh
python3 -IB check_six.py
c++ -std=c++20 -O3 cells.cpp -o ./check-five-cells
./check-five-cells
```

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The [project license](../../../../../LICENSE) covers the code and excludes the written mathematics.
