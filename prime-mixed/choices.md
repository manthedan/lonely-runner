# Counting the choices of multiplier at a pair

[Statement](README.md) · [Transfer](transfer.md) · [Cancellation](cancellation.md)

## 1. A probability bound

For dyadic $`M=1,2,4,\ldots`$ and integer $`j\ge0`$ put

```math
\mathcal D_{M,j}(S)=\{n\subset S:M\le n<2M,\ \omega(n)=j\},
  \qquad K_{M,j}(S)=|\mathcal D_{M,j}(S)|.
```

Choose $`C\ge1`$ with $`I_1,I_2,J\subset[-C/2,C/2]`$. In absolute upper bounds we can enlarge the sparse windows in (8) to the two intervals $`[-CM,CM]`$ for each multiplier of size $`M\le n<2M`$.

Use a nonnegative test $`F(n,S,c,\mathcal Z)`$ in place of the innermost column sum in (8), with either the original or enlarged windows. The expected sum after the error term is bounded by

```math
4C^2\int \mathbb E\left[
  c_H\sum_{n\subset S}w^{\omega(n)} F(n,S,c,\mathcal Z)
\right]\,d\mu_1\,d\mu_2. \tag{9}
```

Here $`\mu_1,\mu_2`$ are the limiting label measures. Indeed the enlarged window product cancels $`n^{-2}`$ up to the stated constant, and we apply the conditional raw bound of [Setup §1](setup.md#1-the-mixed-count-and-the-residual). In (9) use the following independent choices given the labels.

* At each prime where both labels pass equality, include that prime in $`S`$ with probability $`1/p`$, independently. At all other primes omit it.
* Given $`S`$, choose $`c_p`$ independently uniform for $`p\in S`$.
* Independently use the ordinary law of $`\mathcal Z`$.

Write $`A`$ for the primes in the pool where both labels pass equality. Summing over $`n\subset S`$ with no further test gives $`(1+w)^{|S|}`$. Thus for each label pair the mass in (9) without $`4C^2`$ is

```math
c_H\prod_{p\in A}(1+w/p)\le1.
```

After normalization the choices have the following law:

```math
\Pr(p\in S)=\frac{1+w}{p+w}\quad (p\in A),\qquad
\Pr(\{p\text{ divides }n\}\mid S)=\frac{w}{1+w}\quad(p\in S), \tag{10}
```

using independent choices at the primes in each step. The second probability means inclusion in the divisor $`n`$ conditional on $`S`$. The common digits and $`\mathcal Z`$ retain their laws. In particular any upper bound from (9) can just use (10), omitting a factor at most one.

## 2. Many choices in one group

Under (10), for almost every pair of profiles,

```math
\frac12(1+w)H \le |S|\le 2(1+w)H,\qquad
|S|-\omega(n)\ge H/2 \tag{11}
```

with probability tending to one. Indeed (3) and the prime reciprocal sum give $`\sum_{p\in A}1/p=H+o(H)`$ at each such pair. The variables in (11) are sums of independent indicators with means $`(1+w)(H+o(H))`$ and $`H+o(H)`$ respectively and variances at most the means.


On (11) we have $`\log n\le 2(1+w)H e^H`$, so there are $`O_w(H^2e^H)`$ possible pairs $`(M,j)`$ for a fixed $`S`$. And each individual $`n`$ satisfying (11) has conditional probability at most $`(1+w)^{-H/2}=e^{-6H}`$ given $`S`$. Therefore the total probability of (11) with

```math
K_{M,j}(S)<e^{2H}
```

for the group containing $`n`$ tends to zero. By bounded convergence these conclusions hold in the integrated estimate (9). Call a group good when (11) holds with $`j`$ in place of $`\omega(n)`$ and $`K_{M,j}(S)\ge e^{2H}`$. The goodness test is constant across each group.

## 3. Bounding the column multiplicities

First, at each $`n\subset S`$, $`\mathcal I_n(c)`$ has size bounded in distribution by the original ordinary count $`|T^*|`$, even at fixed $`c`$. Indeed for the prescribed congruences the representative in (6) is fixed. Undoing that map takes this set into the ordinary source window. The choice of representative can depend on $`N`$ through $`b`$, since the image time always uses complete periods of the fixed target tests. Thus the domination holds in the limiting laws, also by fixing the residues of all relevant ratios at each finite pool. The count $`|T^*|`$ has finite mean. By (9) the absolute contribution to (8) from groups that are not good is $`o(1)`$. At cost $`o_{B\to\infty}(1)`$ uniformly in $`H`$ we can also replace $`\mathcal I_n(c)`$ by the empty set whenever its size exceeds an integer $`B`$.

In the zero layer write a target column as an integer multiple of a primitive one. Discard columns with absolute multiple greater than $`B`$. Being a multiple of order $`h`$ in the target implies the same in the original source, since the map on lattices in (6) takes source to an index-$`n`$ sublattice of target, **except possibly for primes dividing $`n`$**. At those primes any multiple would violate the required unit test on $`v/p^{e_p}`$. More explicitly, the original target coordinates $`(j,\ell')`$ are divisible by $`h`$. Hence $`h`$ is coprime to $`n`$, $`v/b`$ is divisible by $`h`$ since the row is integral after division, and (6) implies $`h\mid\ell`$ at the source. The mean number of such source columns with absolute multiple greater than $`B`$ tends to zero by dominated convergence against $`|T^*|`$. Thus this second truncation costs $`o_{B\to\infty}(1)`$ by (9).


Finally discard from each remaining $`\mathcal I_n(c)`$ every column belonging to the original $`\mathcal I_{n'}(c)`$ for any *other* $`n'`$ in $`\mathcal D_{M,j}(S)`$. To bound this loss, condition on the labels, $`S,n,\mathcal Z`$ in (10). By independence of the common digits, the probability for each given target column of belonging to both sets is at most

```math
1/\operatorname{lcm}(n,n').
```

Every required digit is specified, since both sets require the marker equality tests. The expected number of possible target columns in the enclosing window of width $`2CM`$ is $`O(M)`$ by ordinary intensity. For different $`n,n'`$ in a common group,

```math
\frac M{\operatorname{lcm}(n,n')}\le\frac{1}{\min\mathcal P}
  \le\exp(-e^{\sqrt H}),
```

since $`n'`$ has at least one new prime. Summing over at most $`2^{2(1+w)H}`$ choices in a good group still gives $`o(1)`$ uniformly. This proves the stated deletion is negligible via (9).

Denote the resulting sets by $`D_n(S,c)`$. For each good group they are disjoint and have at most $`B`$ columns each. Every rational line occurs at most $`2B`$ times among all these columns, by the second truncation for the zero layer and distinctness in the affine case. The sets are known from the record and $`\mathcal Z`$. All deletions have been made in upper bounds on *absolute* costs, so (8) with good groups and these smaller sets remains valid up to $`o_{B\to\infty}(1)+o_{H\to\infty}(1)`$, taking $`H\to\infty`$ first.
