# Popular shifts and a shorter grid for an almost cover

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose at almost every time some runner comes within $`1/N`$ of the starting point. For at most $`N`$ distinct positive integer speeds we force a fixed positive fraction onto a single grid of length strictly below $`N^{3.650}`$ by a power. The speeds can be arbitrarily large.

## 1. Statement

Let $`V`$ be a set of at most $`N`$ distinct positive integers. For uniform $`\theta`$ modulo one write

```math
X_N(\theta)=\#\{v\in V:\|v\theta\|\le1/N\},\qquad
p_N(V)=\Pr(X_N=0).
```

Here $`\|\cdot\|`$ is distance to the nearest integer and $`g[1,L]=\{gj:1\le j\le L,\ j\in\mathbb N\}`$.

**Theorem.** There are absolute constants $`c,\eta>0`$ such that for all sufficiently large $`N`$, if $`p_N(V)<c`$ then

```math
\boxed{\displaystyle
  \max_{g\in\mathbb N}|V\cap g[1,N^{3.650-\eta}]|\ge cN.} \tag{1}
```

In particular $`\Pr(X_N\ge cN)\ge2N^{-4.650+\eta}`$, by taking $`\|g\theta\|\le N^{-4.650+\eta}`$ at a witnessing divisor $`g`$.

This improves the exponent in the [positive fraction theorem](../positive-grid/README.md#1-statement) from $`3.702`$ to $`3.650`$. The [pair theorem](../return-pairs/README.md#1-statement) gives an exponent below $`2.702`$ for a smaller guaranteed number of speeds. Reaching a length $`N^{1+o(1)}`$ with $`N^{1-o(1)}`$ speeds and proving the Lonely Runner Conjecture both remain open in this argument.

## 2. Proof of the theorem

We use the [positive fraction argument](../positive-grid/README.md#2-from-almost-coverage-to-two-kinds-of-speeds) with a strengthened arithmetic estimate. The precise improvement is the following.

**Three-list estimate.** In the [triple estimate for three distinct centers](../positive-grid/sparse.md#1-a-triple-estimate), replace the grid hypothesis by

```math
\sup_g|V_j\cap g[1,N^{3.650-\eta_N}]|=o(N),
  \qquad\eta_N\to0
```

for at least one role $`j`$. The same product upper bound holds. Thus the list satisfying this grid condition may differ from the list of additive energy $`o(N^3)`$. The score caps, elections, radii and all other assumptions are unchanged.

To see why this suffices, if (1) fails choose successively $`c=\eta=1/r`$ and a counterexample with $`N\to\infty`$. This gives $`p_N(V)\to0`$ and the grid hypothesis above for $`V`$. Pass to [polynomial height](../fixed-height/README.md) and make the deletions and decomposition of [the previous proof, §2](../positive-grid/README.md#2-from-almost-coverage-to-two-kinds-of-speeds). A sublist divided by its common divisor still satisfies the grid hypothesis, since a witnessing grid pulls back without increasing its length. Every fixed linear grid has $`o(N)`$ speeds, as required by the scale estimate there.

In [§3 of that proof](../positive-grid/README.md#3-proof-of-the-contradiction) use the new three-list estimate for the [sparse bounds](../positive-grid/sparse.md#2-applications-to-sparse-lists). This replaces the step requiring the exponent above $`b+1`$ with $`b`$ chosen strictly above the weighted threshold. For the [conditional moments and dilations](../positive-grid/inputs.md) the sparse applications require only this same estimate. Any fixed loss factor $`K`$ in a grid length is harmless, since one can use the estimate with $`\eta_N+(\log\max(1,K))/\log N`$ in place of $`\eta_N`$. For the [active layers](../positive-grid/crossing.md) and [mixed moment](../positive-grid/mixed.md) one can use the fixed exponent $`3.6>3.1`$ for their separate grid condition, keeping the strengthened sparse inputs. The remainder of §3 there, from the common intervals at two displacements through the line probability contradiction, is unchanged. This proves (1).

## 3. Proof of the three-list estimate

A shift is a difference of two products of a label and a short coefficient, divided by a specified common modulus. The point of using two lists at once is that they have many shifts in common. This constrains the gcd of the two coefficients in each representation.

1. [From the score to private divisors](reduction.md) keeps the central hits needed for a displacement argument. Applying the divisibility estimate with six additional bits fixes a divisor for each role. A positive excess would give many solutions of a three-term equation.
2. [Duplicate slopes](duplicate.md) bounds the pairs of labels admitting two different coefficient ratios on a short list of shifts. The height bound on one other list gives the required divisor estimate.
3. [Three matrices](matrices.md) uses the independent residue coordinates of the three divisors. The resulting inequality forces the shift counts of the two fastest lists to attain their upper bounds together.
4. [Two alternatives](shifts.md) gives one fixed popular shift or a short arithmetic progression of popular shifts. [Applying the determinant theorem](application.md) excludes both alternatives.
5. [The determinant](determinant.md) treats both cases at once. The multiplicities imposed at one point give a factor at the column label, while coordinate filtrations preserve the factors at the row labels.
6. [Equations on small sets of rows](support.md) uses the determinant bound and the same multiplicities to restrict the leading exponents. [Recovering the missing row](records.md) assembles the equations over successive primes. The [numerical choices](numbers.md) verify the determinant and record inequalities.

## 4. Exact checks

Both the [rational comparisons](check_ballot.py) and [integer recurrence](check_clip.cpp) are part of the proof. Run from this directory with Python 3.10 or newer, a C++17 compiler and assertions enabled.

```sh
python3 -IB check_ballot.py
tmpdir=$(mktemp -d)
g++ -std=c++17 -O3 check_clip.cpp -o "$tmpdir/check_clip"
"$tmpdir/check_clip"
rm "$tmpdir/check_clip"
rmdir "$tmpdir"
```

These checks compute the four maxima used in the proof, test 56 determinant inequalities at the vertices of the two parameter regions and check the record sizes. They also include 62 direct checks of the filtration counts and 124 word comparisons against enumeration. The largest record bound before adding the prime margins is $`4999/5000`$.
