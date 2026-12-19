# Testing all short vectors at one prime

[Overview](README.md) · [A prescribed vector](vector.md)

Use the [simultaneous application](../prime-joinings/process.md#3-simultaneous-application), at fixed color and speed intensities on invariant restrictions as there. There are $`b\ge1`$ representative lattices $`\Gamma_i`$ with dimensions $`r_i\ge2`$. Unweighted, their real lattices and markings have product Haar law. The relevant finite coordinate is $`\lambda_i`$. In particular we may use (1) and (2) of [the vector estimates](vector.md) independently at each factor.

## 1. The average

In each factor take a centered open ellipsoid $`E_i`$. Put $`E=(E_i)_i`$ and write $`E\to0`$ if every largest semiaxis tends to zero. Let

```math
B_i=B(E_i),\qquad B=\prod_i B_i,\qquad
H(X)=\sum_{p\le X}\frac1p,
```

using prime indices. For a prime $`p`$ let $`A_p`$ be the following event.

* Every $`E_i`$ contains just one primitive vector of $`\Gamma_i`$ up to sign, denoted by $`w_i`$.
* For every $`i`$, $`p\mid\lambda_i(w_i)`$.

For an integrable test $`F`$ define

```math
\mathcal M_{E,X} F =
  \frac1{H(X)}\sum_{p\le X}\frac1p
  \frac{p^b}{B}\,\mathbb E[1_{A_p} F]. \tag{5}
```

This definition allows a $`p`$-dependent test by using that test in the corresponding summand. We have

```math
\lim_{E\to0}\lim_{X\to\infty}\mathcal M_{E,X}1=1,
\tag{6}
```

since $`p\,d_{r_i}(p)\to1`$, the prime reciprocal series diverges and (1) holds in each factor.

When the vectors $`w_i`$ exist uniquely, call the observation good at $`X`$ if for each $`i`$

```math
\sum_{p\le X}1_{\{p\mid\lambda_i(w_i)\}}\le2H(X).
\tag{7}
```

For any bounded test we can insert this condition in (5) with error $`o(1)`$ as $`X\to\infty`$ at fixed $`E`$. Indeed given $`A_p`$ and the real lattices, the other prime tests are still independent over the primes, with mean sum and variance at most $`H(X)`$ per factor. Chebyshev gives exceptional probability $`O_b(1/H(X))`$ for each summand after conditioning, and $`\mathcal M_{E,X}1\le1`$ by the primitive mean and (2). This also applies to rates of selected roots in real components if bounded by a fixed intensity.

## 2. The pair estimate

Use ordered pairs of distinct points with positive real displacement, per unit real time. Retain also the finite displacement $`a\in\widehat{\mathbb Z}`$ and the speed and color labels. Let $`I`$ be any measurable condition on the real displacement and speed and color labels, with bounded real displacement. Let $`c_I`$ be the mass of $`I`$ under the product pair measure. In (5) take $`F`$ to be the number of pairs satisfying $`I`$ per unit root time, with

```math
p\nmid a
```

and with the good condition (7). One may use expectation in each real component with its flags, or count directly in a unit root interval. Then

```math
\limsup_{E\to0}\limsup_{X\to\infty}
\mathcal M_{E,X}F \le c_I. \tag{8}
```

In particular, for any rule choosing at most one partner for each root, the same bound holds without (7), by §1 and the bound on the total root rate. If the rule counts by the later endpoint of a pair, use stationarity to change the root when testing all pairs in $`I`$.

To prove (8), use the [product theorem for the pair law](../prime-joinings/products.md#1-product-flags) with [the prescribed vector formula](../prime-joinings/README.md#3-the-joint-law). The pair measure here has total mass $`c_I`$ after the restriction to $`I`$. Disintegrate this finite measure over the displacement, the speed and color labels and the invariant datum of that theorem. At fixed such data, the lattice laws are independent. In all factors they are Haar, with at most **one** exception. In that factor, say $`i`$, the law is Haar with a prescribed primitive vector $`v`$ and marking $`z`$. This use of the product theorem is for all ordered pairs. There is no assumption on the conditional lattice law for selected neighbors.

Where there is no exception, the conditional probability of $`A_p`$ is at most $`B/p^b`$ by (2) and the primitive mean. The normalized contribution per unit pair mass is at most one, even discarding both the test on $`a`$ and (7).

If $`i`$ is exceptional, the remaining factors give at most $`\prod_{j\ne i}(B_j/p)`$, again discarding (7) there. Where $`w_i`$ is outside $`\mathbb R v`$, the remaining normalized contribution is at most

```math
\frac1{H(X)}\sum_{p\le X}\frac1p
  \frac{p Q_p(v,z,E_i)}{B_i}.
```

It is bounded by $`3\zeta(r_i)`$, and its iterated upper limit as $`X\to\infty`$ then $`E\to0`$ is at most one by (3) and (4) of [the vector estimates](vector.md#2-a-divisibility-test). These statements integrate over the fixed finite pair measure by the upper form of Fatou's lemma.
Finally suppose $`w_i=\pm v`$. By the alignment assertion in [the joint law](../prime-joinings/README.md#3-the-joint-law) all but finitely many primes dividing $`a`$ also divide $`\lambda_i(v)=z_1`$. For almost every pair,

```math
\sum_{p\le X}1_{\{p\mid z_1,\ p\nmid a\}}
  =o(H(X)). \tag{9}
```

To see this, the number of primes up to $`X`$ dividing $`a`$ is asymptotic to $`H(X)`$ by the Haar pair law. The same asymptotic holds for the first finite coordinate of **every** primitive vector in each factor. Indeed under the unweighted law, given the real lattice, enumerate the countably many primitive vectors and use (2) and independence over primes at each vector. In each of these assertions the count has mean $`H(X)+O(1)`$ and variance $`O(H(X))`$. Apply Chebyshev along the first crossings of the squares $`n^2`$ by $`H(X)`$, use Borel–Cantelli, then interpolate by monotonicity. Weighting by pairs in bounded real windows preserves all unweighted null sets of the lattice data because those pair counts are integrable. The two asymptotics and the finite exceptions give (9).

In this last case (7) at factor $`i`$ gives the following upper bound per unit pair mass after the other factors have been accounted for.

```math
\frac{1}{B_i}\,
1_{\{\sum_{p\le X}1_{\{p\mid z_1\}}\le2H(X)\}}
  \frac1{H(X)}\sum_{p\le X}1_{\{p\mid z_1,\ p\nmid a\}}.
```

At fixed $`E`$ it tends to zero almost everywhere by (9), and is bounded by $`2/B_i`$. Integrating proves that this contribution vanishes in the first limit. Combining the cases proves (8).
