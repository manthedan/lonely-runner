# Almost covers in a box with no short kernel vector

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Consider integer speeds in a fixed-dimensional progression with a box of volume $`N^{1+o(1)}`$. Suppose the linear form defining the progression has no nonzero integral kernel vector even in a large dilate of the box by a constant times $`N`$. We prove that an almost cover has large additive energy. Unless the first axis already supplies a positive fraction of the speeds, one bounded three-term equation holds on a positive fraction of pairs, even on the coefficient vectors. The generators may be arbitrarily large and all but one of the sides may be arbitrarily short.

## 1. Results

Fix $`d\ge2`$. Take positive integer lengths $`L_1\ge L_2\ge\cdots\ge L_d`$ and $`n\in\mathbb Z^d`$, depending on $`N\to\infty`$, with

```math
P=\prod_i L_i\le NQ,\qquad Q\longrightarrow\infty,\qquad Q=N^{o(1)},
  \qquad \lambda:=\min_{\substack{0\ne u\in\mathbb Z^d\\ n\cdot u=0}}
\max_i |u_i|/L_i>12\cdot10^{10} N.
\tag{1}
```

Let $`V`$ be a set of at most $`N`$ distinct positive integers $`v=n\cdot b_v`$, where $`b_v\in\mathbb Z^d`$ has $`|(b_v)_i|\le L_i`$. Write $`p_N(V)`$ for the measure of times with $`\|vt\|>1/N`$ for every $`v\in V`$, where $`t`$ is uniform modulo one and $`\|\cdot\|`$ is distance to the nearest integer. Write $`E(V)=\#\{(x,y,z,w)\in V^4:x+y=z+w\}`$ for the additive energy. Suppose $`p_N(V)\to0`$.

**Theorem A.** For every fixed $`\kappa>0`$, eventually $`E(V)>N^3Q^{-\kappa}`$.

**Theorem B.** There are constants $`\delta>0`$ and $`B<\infty`$ depending only on $`d`$ such that, eventually, at least one of the following holds.

1. At least $`\delta N`$ labels are on the first coefficient axis. They belong to $`|n_1|\{1,\ldots,L_1\}`$ with $`L_1\le NQ`$.
2. There is a primitive integral triple $`a`$ with nonzero entries and $`\|a\|_\infty\le B`$ for which $`\delta N^2`$ or more ordered triples of distinct labels satisfy

```math
\sum_{i=1}^3 a_i b_{v_i}=0,\qquad
\min_{i<j}\frac{\max(v_i,v_j)}{\gcd(v_i,v_j)}>N^{3/2},
```

and the three coefficient rows have rank two. In particular the corresponding scalar equation holds and $`E(V)\ge\delta^2N^3`$.

In the second alternative use Cauchy on the representations of $`a_1v_1+a_2v_2`$ at $`-a_3v_3`$, then on the two scaled difference counts, as in [dense equations](../dense-equations/README.md#3-additive-consequences). The two theorems have separate proofs after the same initial reduction. Theorem A uses the all-scales moment theorem and does not require vector recovery or the polynomial-height reduction.

## 2. Scope and examples

Condition (1) gives uniqueness of the chosen rows by subtraction. It is unchanged by multiplying all generators by a common nonzero integer. We use a **decreasing** order of lengths here. The [dense-box theorem](../dense-boxes/README.md) orders them increasingly and covers a different range in which there can be short kernel vectors.

Three consequences clarify the alternatives.

* If $`E(V)=o(N^3)`$, the first alternative of Theorem B gives a common grid of length $`N^{1+o(1)}`$ containing $`\gg_d N`$ labels. In particular the raw third moment of the number of hits at radius $`1/N`$ is at least $`N^{1-o(1)}`$ by the [common-grid criterion](../grid-inverse/README.md#the-equivalence).
* Take a translated progression $`A+D([-J,J]\cap\mathbb Z)`$, with $`A,D`$ nonzero integers, $`1\le J\le NQ`$, using the rows $`(j,1)`$ and $`n=(D,A)`$. Then

```math
\lambda=\frac{\max(|A|/J,|D|)}{\gcd(A,D)}.
```

When (1) holds, the second alternative applies to any almost-covering list here. Its equation on the indices is translation-invariant because the second coordinate forces $`a_1+a_2+a_3=0`$.
* The first alternative is necessary. With $`L_1=N`$, $`L_2=1`$, $`n=(N^2,1)`$, take all speeds $`jN^2`$ for $`1\le j\le N`$. Then $`\lambda=N^2`$, and among $`0,N^2t,\ldots,N^3t`$ modulo one two points have distance at most $`1/(N+1)`$. Thus $`p_N=0`$. Every pair has reduced height at most $`N`$.

Both theorems require a box for the almost-covering list. The arguments give no unconditional classification of almost covers.

## 3. Proof index

1. [An estimate for nonzero levels](independent.md) uses a bandlimited function that vanishes exactly on the central level among the levels of a primitive relation. The estimate applies to each triple separately.
2. [Pair geometry](geometry.md) bounds the number of pairs with small reduced height and estimates gcds after restriction to a saturated plane. A simultaneous divisibility test then bounds the coefficients of the central equations.
3. [The common reduction](proof.md#2-obtaining-a-central-score) applies both estimates to the capped score from [the two-displacement inequality](../short-relations/moments.md#4-two-displacements). The [proof of Theorem A](proof.md#3-proof-of-theorem-a) encodes the rows as signed integers and compares two central sections. The [proof of Theorem B](proof.md#4-proof-of-theorem-b) instead uses polynomial height after deletion and [exact recovery](../dense-boxes/vector-recovery.md#3-bounded-equations-in-hit-scores).

## 4. Finite checks

Run the standalone script using Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_kernel.py
```

[The checker](check_kernel.py) tests 1,935 comparisons for noncentral slices and 3,612 central section bounds. On small boxes it checks 286 saturated planes, 981 index cuts, 28,784 triangle relations and 470 signed encodings. The checks use exact arithmetic. The proofs are independent of the finite examples.
