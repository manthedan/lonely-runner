# A range of pair and triple heights forced by almost coverage

**AI-assisted preprint for independent review, 17 December 2026.** Either the speeds have nearly maximal additive energy on the exponent scale or many pairs have an intermediate height after dividing by their own gcd. The lower cutoff is a fixed power above linear and the upper cutoff is a fixed power below cubic. No upper bound on the original speeds is assumed.

[The raw surplus](central.md) · [A single faster speed](fast.md) · [Small normalized heights](low.md) · [Different pair gcds](gcd.md) · [Modular paths](modular.md) · [Divisors in short exponent intervals](divisors.md)

## 1. Results

Let $`N\to\infty`$ and $`V=V_N`$ be sets of at most $`N`$ distinct positive integers. Use uniform time on the circle and write

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for every }v\in V),\quad
E(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\}.
```

An almost cover means $`p_N(V)\to0`$. The pair and triple heights are

```math
H(x,y)=\frac{\max(x,y)}{\gcd(x,y)},\qquad
D(x,y,z)=\frac{\max(x,y,z)}{\gcd(x,y,z)}.
```

**Theorem 1.** There are absolute constants $`\delta,\eta_*>0`$ with the following property. Suppose $`V`$ is an almost cover and $`E(V)\le N^{3-\kappa}`$ for fixed $`0<\kappa<1`$. For all sufficiently large $`N`$ there are at least $`\delta N^2`$ ordered pairs of distinct speeds satisfying

```math
N^{1+5\cdot10^{-7}}< H(x,y)\le N^{3-\eta_*}. \tag{1}
```

One may also require $`H(x,y)\ge N^{1+\kappa-o(1)}`$. In particular at least $`\delta N/2`$ different speeds each belong to some grid

```math
\{g,2g,\ldots,\lfloor N^{3-\eta_*}\rfloor g\},\qquad g\in\mathbb Z_{>0},
```

containing $`N^{1-o(1)}`$ members of $`V`$. The grid may depend on the speed.

Thus if an almost cover has $`o(N^2)`$ pairs in (1), then $`E(V)=N^{3-o(1)}`$. The same follows if every grid as above contains at most $`N^{1-\zeta}`$ speeds for some fixed $`\zeta>0`$. Both conclusions follow by passing to a subsequence in case of failure. The subpower loss in the grid conclusion matters. The theorem supplies no one grid with a majority, and no bound on all the speeds of a counterexample.

For the stronger statement define $`h,h_2`$ to be the least sup norm bounds containing one nonzero, respectively two linearly independent, integer vectors perpendicular to $`(x,y,z)`$. Zeros in individual coordinates are allowed in these minima.

**Theorem 2.** Under the same assumptions there are three disjoint subsets of $`V`$, and ordered triples $`(x,y,z)`$ from their product with positive weights $`w`$ satisfying

```math
\sum w\ge\delta N^2,\qquad
w\le1/h,\qquad
\sum_z w\le1,\qquad \sum_y w\le1,\qquad \sum_x w\le N^{o(1)}
\tag{2}
```

for all fixed pairs in the three respective projections. One may take

```math
\begin{aligned}
  N^{1+10^{-6}}&<D\le N^{3-\eta_*},\\
  N^{1+\kappa-o(1)}&\le H\le D\le H N^{o(1)}
  &&\text{for each of the three pairs},\\
  N^{\kappa/2-o(1)}&\le h\le L N,\qquad
    N/4\le h_2\le N^{2-\eta(\kappa)}.
\end{aligned} \tag{3}
```

Here $`L`$ is absolute and $`\eta(\kappa)>0`$. Every shortest vector has three nonzero entries. The two largest speeds on a triple have ratio at most $`N^{o(1)}`$. In particular the triples number at least $`N^{2+\kappa/2-o(1)}`$. For at least $`\delta N/2`$ choices of $`x`$ there is a matching of at least $`\delta N/4`$ pairs $`(y,z)`$ among them. Indeed for each such $`x`$ of load at least $`\delta N/2`$ one may greedily select an edge and delete its two endpoints at cost at most two.

## 2. Proof

Apply [One polynomial height suffices, Theorem 1](../fixed-height/README.md) and replace $`V`$ by a sublist still almost covering, divided by its gcd. This list lies in $`[1,N^C]`$ for an absolute $`C`$. It still satisfies the energy bound. Pair and triple heights, speed ratios and relation lattices are invariant under common scaling. Thus we can lift the eventual family back to the original speeds.

Use [the raw surplus proposition](central.md). Its starting point is the excess over $`8/N^3`$ per ordered triple in the [capped mixed moment](../short-relations/README.md#3-restoring-the-discarded-hits). A triple is charged at this baseline at most once. The three estimates needed before looking at the relation lattice are as follows.

* [A single faster speed](fast.md) averages the fastest speed list over short intervals of time, paying separately for the endpoints of slower hits.
* [Small normalized heights](low.md) sums the analytic estimates from [An absolute height exponent](../energy-exponent/README.md) at the exact triple gcd. The use of different sets in the three positions lets us avoid charging the first family twice.
* [Different pair gcds](gcd.md) conditions on all lifts of time under multiplication by a pair gcd. A truncated divisibility expansion makes the selection of the first offending pair compatible with this conditioning.

The [slice estimate](central.md#1-a-slice-estimate) shows that, at large $`D`$, the surplus can be taken entirely on numerator vectors perpendicular to a shortest relation. [Modular paths](modular.md) give $`D\le N^{2+o(1)}h`$ after a negligible deletion. [Divisors in short exponent intervals](divisors.md) then gives both

```math
D\le N^{3-\eta_*},\qquad D\le N^{2-\eta'} h
```

for a fixed $`\eta'=\eta'(\kappa)>0`$, preserving an absolute fraction of $`N^2`$ in weight. This yields all of (2)–(3) except the claims about $`h_2`$.

Here is the elementary geometry behind those claims. Put $`\mathbf b=(x,y,z)/\gcd(x,y,z)`$, so $`\|\mathbf b\|_\infty=D`$. A shortest relation $`\mathbf a`$ is primitive in the rank-two integral kernel of $`\mathbf b`$. Extend it to a basis $`\mathbf a,\mathbf c`$ of the kernel. Together with an integer vector pairing to one with $`\mathbf b`$ this is a unimodular basis, hence $`\mathbf a\times\mathbf c=\pm\mathbf b`$. Replace $`\mathbf c`$ by itself minus a multiple of $`\mathbf a`$ to bound its coordinate at a largest entry of $`\mathbf a`$ by $`h/2`$ in absolute value. The two other coordinates are then bounded by $`h/2+D/h`$ by the minors. Minimality implies $`h^2\le2D`$, so $`h_2\le2D/h`$. Conversely the cross product of any two independent relations is a nonzero integer multiple of $`\mathbf b`$, giving $`D\le2h h_2`$ by taking a shortest vector and an independent one of norm at most $`h_2`$.

Every positively weighted triple has some hit at three distinct centers. Its numerator vector $`\mathbf n`$ gives the nonzero relation $`\mathbf b\times\mathbf n=\mathbf b\times(\mathbf n-t\gcd(x,y,z)\mathbf b)`$ of norm at most $`2D/N`$. Thus $`h\le2D/N`$ and $`h_2\ge N/4`$. For the upper bound use $`h_2\le2N^{2-\eta'}`$ and decrease the saving to $`\eta'/2`$. This proves Theorem 2.

Project onto $`x,y`$ to get Theorem 1 using (2) and $`D/H=N^{o(1)}`$. At least $`\delta N/2`$ anchors have $`\delta N/2`$ or more partners. Work still in the polynomial normalization. At each such anchor $`x`$ the possible $`\gcd(x,y)`$ number at most $`\tau(x)=N^{o(1)}`$, so one value $`g`$ accounts for $`N^{1-o(1)}`$ partners. The corresponding grid contains $`x`$ and all these partners. Restore the original common factor in $`g`$ to finish.

The constants and thresholds are ineffective. The results concern necessary structure under the low-energy hypothesis. The conjectured clearance and the unconditional energy-exponent question remain open here.

## Finite checks

Use Python 3.10 or later, with assertions enabled.

```sh
python3 -IB check.py
python3 -IB check_central.py
python3 -IB check_gcd.py
```

[Height and path checks](check.py) enumerate 8,096 pairs of successive minima and 11,416 hit witnesses, compare 240 sliding moments by two exact integrations and check the first-crossing inequalities on 47,840 exponent triples. [Slice checks](check_central.py) test 6,322 levels, 3,804 pair divisors and 50 independent time integrals. [Conditional checks](check_gcd.py) test all 16,547 lifts of 3,326 cells in the selected examples, 3,025 pair moments and 43,308 instances of the ordering of gcd tests. These calculations test finite steps. The limiting arguments and the inputs from the linked preprints require mathematical review.
