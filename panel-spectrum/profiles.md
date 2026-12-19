# The circuit representation

[Overview](README.md) · [The finite checks](check.py)

## 1. Hypotheses

Take a random finite or countable family of points, carrying marks in a standard Borel space $`L`$. Let $`\mu`$ be the intensity of its marks, assumed sigma-finite. Different points may have identical marks. The points form a random simple matroid. Fix $`q\ge2`$, allowing noninteger values. Assume that conditional on each record there are events $`A_x`$ on an auxiliary probability space with

```math
\Pr\left(\bigcap_{x\in S} A_x\right)=q^{-r(S)}
```

for every finite subset $`S`$, with $`r`$ the given matroid rank. Only the finite joint probabilities of these events are used, so their realizations need not be selected measurably. Each closure of rank $`j`$ has at most $`(q^j-1)/(q-1)`$ elements by the [rank bound](../divisibility-panels/rank.md#2-the-rank-and-its-moments). This includes a simple binary matroid with $`q=2`$, taking the events of vanishing of a uniform linear form on any finite span.

Assume the following rule for adjoining a point. For any ordered tuple $`S`$ of distinct points, test its marks and induced matroid by a nonnegative measurable function $`F`$. Sum over such tuples of a fixed length, possibly zero. Then

```math
\mathbb E\sum_S F(S)\sum_{y\notin \operatorname{cl}(S)} h(y)
  =\mu(h)\mathbb E\sum_S F(S). \tag{1}
```

Here and below $`h(y)`$ denotes a test of the mark of $`y`$, and $`\mu(h)=\int h\,d\mu`$. We require (1) for nonnegative bounded $`h`$ of finite-measure support. In particular the intensity of ordered independent $`k`$-tuples is $`\mu^k`$.

Use bounded real tests of finite-measure support. For $`r\ge3`$ define

```math
C_r(f_1,\ldots,f_r)
  =\mathbb E\sum_{(x_1,\ldots,x_r)\ \mathrm{circuit}}
\prod_{j=1}^r f_j(x_j). \tag{2}
```

The sum uses ordered tuples. An independent $`(r-1)`$-tuple has boundedly many completions, by the closure bound. Thus (2) is finite, even absolutely. The same notation with two arguments means $`C_2(f,g)=\mu(fg)`$.

A profile $`M`$ is a real function in $`L^\infty(\mu)`$ taking values in $`[-1,q-1]`$, and $`M(h)=\int M h\,d\mu`$. Use the measurable structure given by these pairings. The set of profiles is a compact metrizable space in the weak-star topology, since $`L^1(\mu)`$ is separable.

**Theorem.** There is a unique sigma-finite positive measure $`\Lambda`$ on the nonzero profiles such that

```math
\int M(f)^2\,d\Lambda\le\int f^2\,d\mu,\qquad
C_r(f_1,\ldots,f_r)=\int \prod_{j=1}^r M(f_j)\,d\Lambda
  \quad(r\ge3). \tag{3}
```

In particular the *same* measure gives the ordered circuit intensities of every length, including odd lengths. All claims concern the original points of the given matroid. The measure can be zero.

Choose a countable rational vector space $`\mathcal D`$ of simple real tests. Take an exhaustion by sets of finite positive measure and include their indicators. Use a countable generating algebra on each member of the exhaustion. We may assume that every bounded real test of finite-measure support is approximable in both $`L^1`$ and $`L^2`$ by tests from $`\mathcal D`$, with bounded supremum norms along the approximation. We can take a strictly positive density $`w`$ with $`\mu(w)=1`$ that is constant and positive on each successive difference of the exhaustion, so $`h/w`$ is bounded for $`h\in\mathcal D`$. The case $`\mu=0`$ is immediate and is omitted.

## 2. Spectral weights from the events

Fix $`n\ge1`$ and an independent ordered tuple $`x=(x_1,\ldots,x_n)`$. For $`I\subseteq[n]`$ write $`x_I`$ for the selected subtuple. On the auxiliary space put

```math
\epsilon_i=q\mathbf1_{A_{x_i}}-1,\qquad
U_z=(q\mathbf1_{A_z}-1)/\sqrt{q-1}.
```

Write $`\mathbb E_*`$ for expectation on this space. For $`z,z'\notin\operatorname{cl}(x)`$, conditioning on all $`A_{x_i}`$ for $`i\in I`$ gives

```math
\mathbb E_*\left[U_z U_{z'}
  \prod_{i\in I} q\mathbf1_{A_{x_i}}\right]
  =\mathbf1_{\{z'\in\operatorname{cl}(x_I,z)\}}. \tag{4}
```

Indeed the conditioning event has probability $`q^{-|I|}`$. Both indicators still have mean $`1/q`$. They agree almost surely under the conditioning if $`z'`$ belongs to the indicated closure, and otherwise are independent under it.

For distinct $`z,z'`$ the right side as a function of $`I`$ is identically zero or of the form $`\mathbf1_{\{D\subseteq I\}}`$ for one nonempty set $`D`$. In the latter case $`x_D,z,z'`$ form a circuit. This is the unique circuit in the independent tuple $`x,z`$ with $`z'`$ appended, which must involve $`z`$ since $`z'\notin\operatorname{cl}(x)`$. For $`z=z'`$ use $`D=\varnothing`$. Consequently by expanding the product,

```math
\mathbb E_*\left[U_z U_{z'}\prod_{i\in J}\epsilon_i\right]
  =\mathbf1_{\{D\ \mathrm{exists},\ D=J\}} \tag{5}
```

for every $`J\subseteq[n]`$.

Use a matrix of measures $`\mathcal S_n(f,g)`$ for $`f,g\in\mathcal D`$ on $`n`$ marked values, each value either $`-1`$ or $`q-1`$. Put $`Y_f=\sum_{z\notin\operatorname{cl}(x)} f(z)U_z`$. For each independent $`x`$ take the auxiliary law of the marks of $`x`$ and the values $`\epsilon_i`$, weighted by $`Y_fY_g`$. Multiply by $`\prod_i w(x_i)`$, sum over $`x`$ and take expectation in the original law. Each diagonal measure is nonnegative, and the sums defining $`Y_f`$ involve only finitely many nonzero entries almost surely. By (5) for the empty set and the independent tuple identity, the marginal measure on the marks alone is

```math
\mu(fg)\,(w\mu)^{\otimes n}. \tag{6}
```

This proves finiteness on the diagonal, and the other measures are finite by polarization. The use of $`w`$ in (1) is justified by nonnegative approximation.

For distinct indices $`i_1,\ldots,i_k`$, $`1\le k\le n`$, and $`h_1,\ldots,h_k\in\mathcal D`$ one has

```math
\int\prod_{j=1}^k
  \frac{\epsilon_{i_j} h_j(x_{i_j})}{w(x_{i_j})}\,d\mathcal S_n(f,g)
  = C_{k+2}(h_1,\ldots,h_k,f,g). \tag{7}
```

Indeed (5) retains exactly the circuits on the indicated coordinates and $`z,z'`$. The factors $`w`$ on the indicated coordinates cancel. The other $`n-k`$ entries of $`x`$ are successive independent extensions of that circuit, in any order. Conversely any such ordered circuit and sequence of extensions provide exactly one term, with $`z,z'`$ outside the closure of the whole tuple $`x`$. Each extra entry contributes $`\mu(w)=1`$ by (1), which proves (7). We used only tests of the actual tuple in (1). No law of the remaining points conditional on that tuple is required.

## 3. Empirical profiles

Under the measures in §2 form the vector with coordinates

```math
M_n(h)=\frac1n\sum_{i=1}^n
\epsilon_i\,h(x_i)/w(x_i),
  \qquad h\in\mathcal D.
```

Each lies in a fixed compact interval depending only on $`h`$. On a common subsequence the pushed-forward measures converge weakly for all $`f,g\in\mathcal D`$. Indeed take a diagonal subsequence for the diagonal measures on the countable product of intervals, then polarize. Write the limits as $`\Sigma_{f,g}`$. They are bilinear over the rationals and positive semidefinite as a matrix of measures.

These measures are supported on profiles. Rational linearity in $`h`$ is exact before taking limits. Under each diagonal measure, (6) gives

```math
|M_n(h)|\le\frac{q-1}n\sum_i |h(x_i)|/w(x_i)
  \longrightarrow(q-1)\|h\|_1
```

in the sense that the right hand side converges in probability after normalization whenever the total mass is positive. Thus almost surely $`|M(h)|\le(q-1)\|h\|_1`$ simultaneously on $`\mathcal D`$, giving the asserted $`L^\infty`$ representation by continuity and duality. For nonnegative $`h`$ the corresponding lower bound is $`M(h)\ge-\|h\|_1`$ since $`\epsilon_i\ge-1`$, which gives the required asymmetric range. The coordinate realization is measurable, since the tests in $`\mathcal D`$ are dense in $`L^1`$ and separate profiles.

For $`k\ge0`$ one now has

```math
\int\prod_{j=1}^k M(h_j)\,d\Sigma_{f,g}
  = C_{k+2}(h_1,\ldots,h_k,f,g). \tag{8}
```

Indeed expand the empirical averages before the limit. Terms with repeated indices have total absolute contribution $`O(1/n)`$ for fixed tests by boundedness of $`h_j/w`$ and bounded total variation. Use (7) for the others and (6) for the empty product.

## 4. Symmetry gives rank one

Permuting the entries of (8) shows the equality of measures

```math
M(h)\,\Sigma_{f,g}=M(f)\,\Sigma_{h,g}. \tag{9}
```

The measures agree against all polynomials in the profile evaluations on $`\mathcal D`$. These polynomials are uniformly dense in the continuous functions by Stone–Weierstrass. On $`M(h)\ne0`$, using symmetry again gives

```math
\Sigma_{f,g}
  = M(f)M(g)\,\frac{\Sigma_{h,h}}{M(h)^2}.
```

The quotient is independent of the chosen $`h`$ on overlaps, by the same equality. It defines a positive sigma-finite measure $`\Lambda`$ on all nonzero profiles, using a countable cover by $`|M(h)|\ge1/j`$ with $`h\in\mathcal D`$ and positive integers $`j`$. There may be additional mass in the $`\Sigma_{f,g}`$ at zero. From (6) and (8) we obtain exactly (3) for tests in $`\mathcal D`$.

Extend to the specified bounded tests by the approximations in §1. For a changed test in (2), use the bound by the maximum number of completions times its $`L^1`$ norm times the $`L^1`$ norms of $`r-2`$ other tests and the supremum norm of the remaining test. This follows from the completion bound and the independent intensity. For $`\Lambda`$, the square estimate extends by Fatou using $`L^1`$ convergence of the tests. The integral of products then converges by the square estimate on two factors, including the changed one, and $`|M(h)|\le(q-1)\|h\|_1`$ on the others.

Finally, for any measure satisfying (3), all polynomial integrals against the finite measure $`M(h)^4\Lambda`$ are prescribed by the circuit intensities. Extend the latter measure by zero at the zero profile. Polynomial density determines this measure uniquely, and division on the preceding countable cover gives uniqueness of $`\Lambda`$. In particular any measurable relabeling with measurable inverse preserving $`\mu`$ and all the circuit intensities preserves the profile law under the corresponding change of variables.
