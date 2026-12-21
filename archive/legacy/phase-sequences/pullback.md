# Many nearly constant characters

[Choosing the endpoint](regular.md) · [Countable support](atoms.md)

## 1. Comparing a source and a target

Use (14) and require [both good arrays](profiles.md#1-two-arrays) at the source and at the target. Recall $`\mathcal M=d\Gamma(X_0)`$, and let $`K_f(X)=\prod_\ell K_\ell(X)`$ be the product of finite local modules for the marked coset. Exactly as for [the simultaneous digits](../phase-prefixes/quotient.md#2-simultaneous-digits),

```math
\mathcal M\subseteq\Gamma(X),\qquad q\Gamma(X_0)\subseteq\Gamma(X'),
  \qquad
K_f(X)/(dK_f(X_0))\ \simeq\ \prod_{p\mid d}\mathbb F_p \tag{22}
```

with the last map given by the $`\gamma_p`$ from (1). Indeed by (12) the factors of $`d`$ in the bottom array have distinct exceptional places equal to themselves. Starting from $`X`$ project at any one of them first. This gives its digit kernel there, unchanged by restricting at all other factors in scaled coordinates. Likewise for $`q`$ at the target, since its first label is $`b\bmod q`$. Thus in source Euclidean coordinates

```math
D=\operatorname{covol}(\mathcal M)=d\Delta(X),\qquad
K_\infty(X')=(q/d)K_\infty(X). \tag{23}
```

The real body comparison uses independence at infinity in every restriction.

For each $`p\in\mathcal J`$ define

```math
B_p=\begin{cases}
  K_p(X),&p\mid d,\\
  p^{-1}K_p(D_p X),&p\nmid d.
\end{cases}
```

Then $`B_p`$ contains the local module $`dK_p(X_0)`$ with index $`p`$ by the bottom array and, for $`p\nmid d`$, the upward edge at $`p`$.

With $`B'_p`$ defined at the target using $`q`$ we have

```math
B'_p=(q/d)B_p\quad(p\in\mathcal J).
```

Here is the [single-place comparison](../phase-coincidence/comparison.md#1-testing-at-a-single-place) in these arrays. With $`g=(q,d)`$ put $`Q=q/g,D_1=d/g`$. The configurations $`D_Q X`$ and $`D_{D_1}X'`$ differ by an integral translation. For $`p\mid qd`$ their modules at $`p`$ are respectively $`Q B_p`$ and $`D_1 B'_p`$. Indeed $`p\mid d`$ means that $`p`$ is absent from $`Q`$, and the other factors of $`Q`$ have scalar changes at $`p`$. If $`p\nmid d`$ then $`p\mid Q`$ and the same reasoning applies after enlarging by $`p`$ first. The target argument interchanges $`q,d`$. If $`p\nmid qd`$, compare instead at the common enlargement by $`pQ`$ on the source and $`pD_1`$ on the target. The modules are now $`pQ B_p`$ and $`pD_1 B'_p`$. Only squarefree subproducts are used.

For each $`p\in\mathcal J`$ the condition that $`v\in\mathcal M^*`$ be integral on $`B_p`$ is therefore the kernel of a surjective additive $`\pi_p:\mathcal M^*\to\mathbb F_p`$, by local duality. These maps depend only on the source. For every nonzero integral row $`w'\in\Gamma^*(X')`$ we have

```math
v=(q/d)w'\in\mathcal M^*,\qquad
\{p\in\mathcal J:\pi_p(v)=0\}=F_{\mathrm{all}}(w';X'). \tag{24}
```

Indeed (22) gives the inclusion. Every factor of $`q`$ passes. Elsewhere integrality on $`B'_p`$ is exactly a regular return at $`w'`$, by eligibility and the upward array there. Also $`|v|\le 2|w'|`$ in the respective Euclidean coordinates. The physical frequency scales by $`q/d`$ and the hidden dual norm is unchanged by the covariance transformation in (23).

## 2. Success on many branches

Fix $`0<\tau<1`$ and any data event $`E`$ of positive $`\nu`$-measure on the original window. We claim that on a positive fixed mass of sources in $`E`$, including the independent choice of $`h`$, we can form a probability $`f`$ on nonzero $`v\in\mathcal M^*`$ with

```math
|v|\le 2B,\qquad |\widehat\rho_z(v/m_0)|\ge1-\tau/100
  \quad\text{on its support},\qquad
\|f*f*f\|_\infty\ll 1/d. \tag{25}
```

Here $`B,m_0`$ are fixed with $`m_0`$ a positive integer. We can impose (22) at the source, and fix upper bounds for the basis lengths of $`\Gamma(X)`$ and its dual basis in source Euclidean coordinates. All constants may depend on $`E,\tau`$ and the experiment. They are independent of $`H`$.

On the target window choose a measurable nonzero row $`w'/m_0`$ with $`w'\in\Gamma^*(X')`$, $`|w'|\le B`$ and

```math
|\widehat\rho_{z'}(w'/m_0)|\ge1-\tau/100.
```

This is possible outside arbitrarily small mass by [the nearly constant character theorem](../phase-rigidity/README.md#2-results), taking $`m_0`$ a sufficiently large factorial and then $`B`$ sufficiently large. Indeed the countable rational rows have supremum modulus one for the normalized singular law. Use the first successful row in a fixed enumeration.

Choose errors small compared to $`\nu(E)`$. The exchange gives both marginal bounds for the arrays and this target choice. Cut also to the basis bounds at the source, so $`\Delta(X)`$ and its reciprocal are bounded. Require (16), (17), (20) at the source, and (21) at the target with the same parameters. These may all be imposed with total lost mass less than $`\nu(E)/8`$ by [the endpoint estimates](regular.md#3-the-resulting-cuts). Thus on at least half the mass of $`E`$ the source passes and at least half the conditional probability of the exchange gives successful branches. This step only tests membership in $`E`$ at the source.

## 3. Multiplicity

Fix such a source. Assign to $`v=(q/d)w'`$ the probability of each successful branch giving that row, adding over all choices. This gives a measure $`g`$ of mass at least $`1/2`$ satisfying the support restrictions in (25) by (15) and (24).

Take $`\mathcal P=\mathcal J\cap(Y,U]`$. By (16) this is a list as in [the lattice sieve](sieve.md#1-a-finite-measure-on-a-dual-lattice), and the lattice there satisfies the required minimum by (20) with $`a_0`$ as the exponent. For each row in the support the set $`R(v)`$ there equals $`F(w';X')`$ on **every** successful branch giving the row, by (24). In particular (7) holds by (21).

All prime factors of $`q`$ are in the set on the left in (24). At most $`C_1`$ members of that set are above $`U`$. After fixing any subset of these at most $`C_1`$ primes, the logarithm of the remaining product must lie in a translated interval of length $`\log 2<1`$. Hence for the fixed row there are at most

```math
2^{C_1} 2^{|R(v)|} W(R(v))/L
```

possible $`q`$.
All the $`b`$ for one $`q`$ cost at most $`1/|\mathcal D|`$ in total. By (17) and (23),

```math
g(v)\ll \frac{2^{|R(v)|}W(R(v))}{D Z},
  \qquad Z\asymp L/\log Y.
```

Lemma 2 now discards at most $`1/4`$ of mass for $`W`$ above a sufficiently large fixed threshold and gives a bound $`O(1/D)`$ for the supremum of the threefold convolution after this deletion. Normalize the remaining mass, which is at least $`1/4`$, to obtain (25).
