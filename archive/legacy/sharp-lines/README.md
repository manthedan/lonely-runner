# Sharp short-vector probabilities for changes of prime

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A short vector in a lattice can persist under a change of one prime divisor. If no vector of bounded length can persist, we show that the probability of a short vector after the change agrees to first order with the Haar probability. This permits a comparison in which the second test asks for short vectors in many more lattices than the first. The constants in the comparison are absolute, even for an arbitrarily large fixed tuple of arbitrarily large fixed ranks.

## 1. A uniform random line

Let $`\Lambda\subset\mathbb R^r`$ be a lattice of covolume one with $`r\ge2`$, and $`L_p\subset\Lambda`$ a sublattice of prime index $`p`$. These lattices may vary. Take a different prime $`q`$ with $`t=q/p`$ in a fixed compact interval $`J_0\subset(0,\infty)`$ and choose a line $`\mathcal L_q`$ uniformly among the one-dimensional subspaces in $`\Lambda/q\Lambda`$. The target lattice is

```math
\Lambda'=t^{1/r}\{w/q:w\in L_p,\quad
w\bmod q\Lambda\in\mathcal L_q\}. \tag{1}
```

This is the change in [Finite Neighbors (3)](../finite-neighbors/frames.md#1-the-frame-data). It gives a lattice of covolume one.

Let $`l_1\le\cdots\le l_r`$ be the successive minima of $`L_p`$ for the Euclidean ball. Put $`b_r(\delta)=\Pr(\lambda_1<\delta)`$ on the Haar space of lattices of covolume one, where $`\lambda_1`$ denotes shortest nonzero length.

**Theorem 1.** For any sequence as above with $`p\to\infty`$ and $`l_1\to\infty`$,

```math
\limsup_{p\to\infty}
  \left|\frac{\Pr(\lambda_1(\Lambda')<\delta)}{b_r(\delta)}-1\right|
  \ll_{r,J_0}\delta^r\qquad(0<\delta<1/4). \tag{2}
```

For the upper bound on the ratio it suffices that $`l_r/q\to0`$ and $`t^{1/r}l_1\ge\delta`$.

## 2. Two tests

Take finite sets $`I\subseteq J`$, allowing equality and also $`I=\varnothing`$. For each $`i\in J`$ let $`\Lambda_i`$ have rank $`r_i\ge2`$, the lattices independent Haar of covolume one. At each prime $`p`$ prescribe a hyperplane $`\mathcal H_{i,p}`$ and line $`\mathcal L_{i,p}`$ modulo $`p`$ with these laws given the ordinary lattices.

* The pairs are independent over indices and primes.
* The hyperplane and line are separately uniform. They may be dependent at the same index and prime.

The same hypotheses can be imposed conditionally on other data as in [Mixed Frames](../mixed-frames/README.md#2-result). Use the preimage $`L_{i,p}`$ of the hyperplane. For any $`D\subseteq J`$ write

```math
B_D=\{\lambda_1(\Lambda_i)<\delta\ (i\in D)\},\qquad
b_D=\Pr(B_D)=\prod_{i\in D}b_{r_i}(\delta).
```

Abbreviate $`B_{\{i\}},b_{\{i\}}`$ to $`B_i,b_i`$ when the subscript denotes an index. Use primes $`p,q`$ as in (1) for all indices, writing $`B'_D`$ for the target test.

Fix $`0<\gamma<1/2`$ and $`0<\epsilon<1`$. Use the empirical fractions of primes $`q\ne p`$ in

```math
[p,(1+\epsilon)p],\qquad[\gamma p,2\gamma p], \tag{3}
```

respectively. Call an index old at $`p`$ if $`\lambda_1(L_{i,p})<\delta`$.

**Theorem 2.** For every sufficiently small fixed $`\delta>0`$, almost surely the following hold at every sufficiently large $`p`$.

* At most one index in $`J`$ is old. When no index in $`I`$ is old, the first fraction with $`B'_I`$ is at most $`C_* b_I`$.
* When $`i\in I`$ is old, the first fraction with $`B'_I`$ is at most $`2 b_I/b_i`$. The second fraction with $`B'_J`$ is at least $`b_J/(2 b_i)`$. A nonzero vector in $`L_{i,p}`$ below the threshold persists below the threshold in the second test.

The constant $`C_*`$ is absolute. The required smallness of $`\delta`$ can depend on the ranks and $`\gamma`$, and the starting prime may depend on all parameters and the sample.

There is also the following estimate on the reverse weights. Let $`\beta_q\ge0`$ be finitely supported weights depending on $`T`$ on primes tending to infinity, with $`\max_q\beta_q\to0`$ and $`m_T=\sum_q\beta_q/q=O(1)`$. Put

```math
A_i(q)=1_{\{\lambda_1(L_{i,q})<\delta\}}.
```

One may replace this indicator by zero at any primes, even adaptively.
For each $`i\in J`$ we have

```math
\lim_{\delta\downarrow0}\limsup_{T\to\infty}
  \frac1{b_J}\mathbb E\left[
  1_{B_J}\left(\sum_q\beta_q A_i(q)-m_T 1_{B_i}\right)_+
\right]=0. \tag{4}
```

The same bound applies after integration on a fixed finite measure space of parameters having the stated conditional laws, for instance on a bounded interval of log widths.

## 3. Proof

* [Primitive vectors](primitive.md) gives the leading constant by counting vectors one per sign, and proves Theorem 1.
* [Two empirical fractions](fractions.md) gives Theorem 2. The only possible loss in the leading constant for the first upper bound comes from **one factor of rank two**.

## 4. Finite checks

With Python 3.10 or later and assertions enabled, run [the script](check.py).
~~~sh
python3 -IB check.py
~~~

* In 16 boxes and ellipsoids the script projects 10,352 vectors, then retains 6,876 after the primitive and last-coordinate tests. The survivors meet 6,380 lines. It checks (7) at all 734 unordered collisions among them.
* At 890 hyperplanes the script tests 75,350 vector memberships, with 13,537 successes. In 19 cases a success needs the extra multiple term in (8).
* In 18 tests of two factors it checks the two product probabilities by enumerating 53,334 choices of incident or nonincident flags.

The computations check finite counting identities. They do not test the limiting probability statements.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
