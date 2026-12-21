# Speeds winning at few centers in an almost cover

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For a finite set $`V`$ of positive integer speeds, write $`\omega_v`$ for the fraction of numerators $`n`$ modulo $`v`$ for which $`v\in V`$ is the least speed giving the center $`n/v`$ modulo one. We call these the centers won by $`v`$. Among intervals of radii $`1/(Nv)`$ at the same center, the least speed gives the longest interval.

Suppose $`|V|\le N`$ and these intervals almost cover the circle. For every fixed $`\varepsilon>0`$, either many pairs have small reduced height or **a positive proportion of the labels have $`\omega_v\le\varepsilon`$**. For those labels it suffices to test just smaller speeds $`v/d\in V`$ for bounded squarefree divisors $`d>1`$. The proportion and the bound on $`d`$ can depend on $`\varepsilon`$. We will also obtain geometric and quadratic patterns consisting entirely of such labels.

We first give a finite inequality, then apply the [density near the origin](../central-rays/slabs.md) to prove the [alternative for arbitrary speeds](#3-the-alternative-for-arbitrary-speeds).

## 1. A weighted antichain estimate

Let $`\mathcal P`$ be a finite nonempty set of primes and put

```math
M=\prod_{p\in\mathcal P}p,\qquad
m_A=\prod_{p\in A}p\quad(A\subseteq\mathcal P),\qquad
s=\sum_{p\in\mathcal P}\frac1p.
```

Consider any family $`\mathcal F`$ of subsets of $`\mathcal P`$. At $`A\in\mathcal F`$ put

```math
\mathcal R_A=\{m_A/m_C:C\in\mathcal F,\ C\subsetneq A\},\qquad
w_A=\Pr_{n\bmod M}(d\nmid n\ \text{for all }d\in\mathcal R_A),
```

with $`n`$ uniform. Put $`w_A=0`$ outside $`\mathcal F`$. For instance, take any positive integer $`b`$ and $`\mathcal F=\{A:b m_A\in V\}`$. Then $`\omega_{b m_A}\le w_A`$ on $`\mathcal F`$. Indeed each tested ratio $`d`$ divides $`m_A`$. If $`d\mid n`$ then the smaller speed $`b m_A/d`$ gives the same center with numerator $`n/d`$. All the tests have the same joint law modulo $`M`$ as modulo $`b m_A`$.

**Lemma.** For every family $`\mathcal F`$,

```math
2^{-|\mathcal P|}\sum_{A\subseteq\mathcal P} w_A
  \le \mathbb E\!\left[2^{-D}\binom{D}{\lfloor D/2\rfloor}\right]
  \le \sqrt{\frac{1-\exp(-s)}{s}}. \tag{1}
```

Here $`D`$ is the sum of independent Bernoulli variables with probabilities $`1/p`$ over $`\mathcal P`$.

Use one uniform $`n\bmod M`$ for all the vertices. Put $`E=\{p\in\mathcal P:p\mid n\}`$. By the Chinese remainder theorem $`|E|`$ has the stated law of $`D`$. Partition the vertices $`A`$ by $`A\setminus E`$. In each resulting Boolean cube of dimension $`D`$, a member passing all its tests must be inclusion-minimal among the members of $`\mathcal F`$ there. Otherwise a proper subset $`C`$ in the same cube would give $`m_A/m_C\mid n`$.

Thus the passing members are an antichain. A maximal chain formed by adding the $`D`$ primes in uniform random order meets this antichain at most once. Every vertex of the cube is visited with probability at least $`1/\binom{D}{\lfloor D/2\rfloor}`$. This bounds the passing proportion by $`2^{-D}\binom{D}{\lfloor D/2\rfloor}`$, also for $`D=0`$. Average over $`n`$ to obtain the first inequality.

For $`D=2j`$, the square of this proportion times $`D+1`$ is $`\prod_{i=1}^j(1-1/(4i^2))\le1`$. At $`D=2j+1`$ the proportion is the preceding one times $`(2j+1)/(2j+2)`$, so the same bound holds. By Cauchy–Schwarz the square of the middle term in (1) is at most

```math
\mathbb E\frac1{D+1}
  =\int_0^1\prod_{p\in\mathcal P}\left(1-\frac{1-t}{p}\right)\,dt
  \le\int_0^1\exp(-(1-t)s)\,dt=\frac{1-\exp(-s)}s.
```

This proves (1). We can make the right side arbitrarily small even while avoiding any prescribed finite primes. Indeed $`\prod_{p\le Q}(1-1/p)^{-1}`$ dominates the harmonic sum through $`Q`$, so the sum of reciprocal primes diverges.

The [sharp bounds](sharp.md) give the additional upper bound $`3/s`$ for the left hand side of (1) and give the asymptotic maximum $`(2+o(1))/s`$ for that average as $`s\to\infty`$. For the winning fractions when all smaller speeds in the divisor family compete, the [exact maximum average](sharp.md#3-all-competitors-in-a-divisor-cube) is $`\prod_{p\in\mathcal P}(1-1/(2p))`$. The proof of the next section needs only (1).

## 2. Low winning fractions in one centered progression

Use the subsequence and the presentation of [the symmetric window bound](../central-rays/slabs.md#1-symmetric-windows). Write $`B_N'`$ for a shrinking horizontal basis matrix of determinant $`1/N`$, $`d`$ for its dimension and $`\Phi_N:\mathbb Z^d\to\mathbb Z`$ for the integral linear speed map. This map is eventually injective on every fixed bounded window in the coordinates $`B_N'j`$.

The only density hypothesis needed below is the following one. There are constants $`c,r_0>0`$ such that for every positive integer $`h`$ and every bounded Borel set $`U`$ inside $`\{|x|<r_0\}`$ with null boundary and $`tU\subseteq U`$ for all $`|t|\le1`$,

```math
\liminf_N\frac1N\#\{j\in h\mathbb Z^d:
B_N'j\in U,\ \Phi_N(j)\in V\}
\ \ge\ c h^{-d}\operatorname{vol}(U). \tag{2}
```

Fix $`0<\varepsilon<1`$. We say that a label $`v`$ is **certified** in a set of speeds if there is a set of ratios $`\mathcal R`$ with

```math
1<d'\mid v,\qquad v/d'\ \text{in the same set}\quad(d'\in\mathcal R),
  \qquad
\Pr_{n\bmod v}(d'\nmid n\ \text{for all }d'\in\mathcal R)
  \le\varepsilon. \tag{3}
```

This implies $`\omega_v\le\varepsilon`$ in that set and in every larger list containing it.

**Proposition.** The bound (2) still holds, with a new positive constant $`c_\varepsilon`$ independent of $`h,U`$, if the counted labels must be certified using only the labels of (2) in that very window and sublattice. All ratios can be required to divide one fixed squarefree integer $`M`$. We may forbid any prescribed finite set of primes in $`M`$, allowing the constants to depend on this choice.

Choose $`\mathcal P`$ with $`1/\sqrt s<\varepsilon c/4`$ and take $`M`$ as in §1. If $`\operatorname{vol}(U)=0`$ there is nothing to prove. Otherwise use the common set of base indices

```math
\mathcal J_N=\{j\in\mathbb Z^d: B_N'j\in (hM)^{-1} U\}.
```

By shrinking mesh and the boundary hypothesis,

```math
|\mathcal J_N|\sim N(hM)^{-d}\operatorname{vol}(U).
```

At each $`A\subseteq\mathcal P`$ apply (2) with modulus $`h m_A`$ and set $`(m_A/M)U`$. The map $`j\mapsto h m_A j`$ takes the common base bijectively to this set of indices before testing membership in $`V`$. Consequently the fraction of base indices satisfying

```math
h m_A\Phi_N(j)\in V
```

has lower limit at least $`c`$. All these labels lie in the window and sublattice of (2). The entire finite cube is fixed before taking $`N\to\infty`$.

For each base index with $`\Phi_N(j)>0`$, use the family of successful vertices in (1) with $`b=h\Phi_N(j)`$. Nonpositive bases have no successes. At most a proportion $`1/(\varepsilon\sqrt s)<c/4`$ of all base-vertex pairs are successful with $`w_A>\varepsilon`$. Hence for all sufficiently large $`N`$ some vertex gives at least $`c|\mathcal J_N|/2`$ successful labels with $`w_A\le\varepsilon`$. The ratios $`\mathcal R_A`$ certify them by (3). They give distinct labels by injectivity at this fixed vertex. Thus $`c_\varepsilon=c/(3M^d)`$ suffices.

In particular the [slab and small-speed bounds](../central-rays/slabs.md#2-slabs-and-small-speeds) persist for labels satisfying (3). The finite net of directions in the slab proof applies with the same new constant across all its windows.

## 3. The alternative for arbitrary speeds

For a set $`V`$ of at most $`N`$ distinct positive integers write

```math
p_N(V)=\Pr_\theta(\|v\theta\|>1/N\text{ for all }v\in V),
  \qquad H(v,w)=\frac{\max(v,w)}{\gcd(v,w)},
```

where $`\theta`$ is uniform modulo one and $`\|\cdot\|`$ denotes distance to the nearest integer.

**Theorem.** Fix $`0<\varepsilon<1`$, an integer $`h\ge1`$ and $`\mu>b_*`$, where $`b_*=2.704189443\ldots`$ is the [five-prime exponent](../three-omissions/README.md#1-weighted-triples). There exist $`\delta>0`$, $`C<\infty`$ and $`N_0`$ such that if $`N\ge N_0`$ and $`p_N(V)<\delta`$, then at least one of the following holds.

1. At least $`\delta N^2`$ ordered pairs have $`H(v,w)\le N^{\mu-\delta}`$, and some positive integer $`g`$ satisfies

```math
|V\cap g[1,N^{\mu-\delta}]|\ge N\exp(-C\log N/\log\log N),
```

where $`g[1,L]`$ is the set of positive multiples $`gi`$ with $`i\le L`$.
2. At least $`\delta N`$ labels $`v\in V`$ are divisible by $`h`$ and have $`\omega_v\le\varepsilon`$. Each has a certificate (3) using squarefree ratios at most $`C`$, with all the smaller labels in $`V`$ and divisible by $`h`$.

Moreover both geometric progression conclusions of [Geometric progressions §1](../central-rays/README.md#1-the-alternative), including the arrays with quadratic parameters, hold in the second alternative with every entry certified as in item 2. Here fix also the lengths and the integer base before choosing the constants.

**Proof.** If the theorem fails, take failures with $`\delta=1/j`$, $`C=j`$ and $`N\to\infty`$. The [height reduction and subsequence argument](../central-rays/patterns.md#2-quantifiers-and-height) gives an almost-covering sublist of polynomial normalized height. After division by its gcd only $`o(N^2)`$ pairs can have height at most $`N^{\mu-1/j}`$, since otherwise the divisor bound gives item 1 after restoring the normalization. Thus on a further subsequence the [symmetric window bound](../central-rays/slabs.md#1-symmetric-windows) supplies (2). Apply §2 at the fixed modulus $`h`$ and one fixed small ball of positive volume. It gives a fixed positive proportion in item 2, with all ratios bounded by a fixed $`M`$.

For the stronger conclusion apply [the geometric and quadratic pattern argument](../central-rays/patterns.md#1-returning-to-actual-speeds) using just the certified labels. Its input is a positive proportion in the balls at moduli $`h a^i`$ for a fixed base $`a\ge2`$, with a lower bound on the relative density independent of $`i`$ and the radius. The proposition gives precisely this input, and all the smaller labels used in the certificates are divisible by $`h`$. The same negligible set of exceptional pairs suffices for the cross-column exclusions. Restoring the common gcd scales all entries and the two quadratic parameters by that integer. A ratio $`d'`$ in (3) continues to block exactly the numerators divisible by $`d'`$ with the same joint law, since the original ratios all divide the label. Divisibility by $`h`$ persists. Enlarging back to the original list preserves every certificate. This contradicts the assumed failures.

The same conclusions hold in the [planar version](../central-rays/README.md#2-planar-boxes), where item 1 is replaced by the axis alternative and the cross-column cutoff by the one indicated there. Indeed the [planar reduction](../central-rays/patterns.md#2-quantifiers-and-height) supplies the same symmetric window bound.

The positive proportion supplied here depends on the fixed $`\varepsilon`$ and can shrink as $`\varepsilon`$ decreases.

## 4. Restricted numerators and iterated certificates

For any prescribed modulus $`Q`$ the proposition can require (3) even after conditioning the numerator on any residue modulo $`Q`$, provided $`Q\mid h`$. Choose the primes outside the divisors of $`Q`$. At every certified label, the least common multiple of its tested ratios divides that label and is coprime to $`Q`$. The Chinese remainder theorem gives the same joint law of divisibility tests within each residue. For the theorem one can replace $`h`$ by $`\operatorname{lcm}(h,Q)`$.

The proposition also iterates to any fixed depth. At each step require the smaller labels in (3) to have certificates to the previous depth inside the same window and sublattice. Indeed apply the previous density bound to each of the smaller windows and higher moduli used in §2. Keep a vertex of the new cube exactly when the required earlier certificates exist there. Apply (1) to these families. Each successful smaller vertex then already has its earlier certificates inside the desired window and sublattice. The new density constant remains independent of $`h,U`$.

One may choose disjoint finite sets of primes at the successive depths. The resulting tree of smaller labels has no repetitions, since two different paths have different products of ratios, as seen prime set by prime set. One may also require any fixed minimum branching by excluding all sufficiently small primes throughout. Indeed each ratio then blocks at most the reciprocal of the chosen lower bound on its prime factors, and together the ratios must block probability at least $`1-\varepsilon`$. The constants can depend on depth and branching.

## 5. Finite checks

Run the [antichain checks](check_antichain.py) and [descending chain checks](check_sharp.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_antichain.py
python3 -IB check_sharp.py
```

The first script enumerates 66,068 families and 1,052,744 erasure tests. It also checks 21,504 conditional numerator residues. The second script checks [the sharper estimates](sharp.md#4-checks) by enumerating 257 possible paths and comparing to direct numerator counts.
