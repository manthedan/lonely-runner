# A matched frequency and a random crossing level

[Theorem](README.md) · [Scores](scores.md) · [Frequency sum](rows.md)

## 1. A continuous test

Use the mesh on $`I_R`$ from [the frequency sum](rows.md#1-the-mesh-and-the-crossing),
and now take $`\tau,c`$ in the **same interval of the finest mesh**.
For $`p\in G_j`$ this gives $`|c_j-\tau|\log p\le L^{-2}`$.
Use the hypotheses of [the small parameter estimate](scores.md#3-small-parameters-on-the-original-inputs),
including (9). Define

```math
X_j=(S_{\le j}-2H_j)/\sqrt L,\qquad d'_j=3(t_j-H_j)/\sqrt L,
  \qquad 0\le j\le n.
```

In particular $`X_0=0`$. Define the continuous function
$`\Psi(u)=\min(1,\max(0,u-1))`$ and the operator

```math
D(c)=\Psi\!\left(\max_{0\le j\le n}(X_j-d'_j)\right)
  =\int_1^2\sum_{j=1}^n P_j(c,b)\,db \tag{20}
```

by joint spectral calculus. The $`j=0`$ entry cannot cause a crossing.
The integral identity holds because we test the **first** crossing
of (11).

Let $`(B(t):0\le t\le1)`$ be standard Brownian motion, centered
Gaussian with covariance $`\min(s,t)`$ and continuous paths. Use
the scalar

```math
\beta_G=\mathbb E\Psi\left(
  \max_{0\le j\le n}
\big(\sqrt2 B(H_j/L)-d'_j\big)\right).
```

Then $`\beta_G\ge\beta_0(M)>0`$ for all large $`L`$. Indeed
$`H_n/L\to1`$ and $`d'_n\le3M`$ by (4). The probability of the
last Gaussian variable exceeding $`2+3M`$ is bounded below.

**Lemma.** Uniformly under these hypotheses,

```math
\langle D(c) f,f\rangle=\beta_G\|f\|^2+o(1). \tag{21}
```

The corresponding mixed inner product holds by polarization for
any two such inputs since the $`L^1,L^\infty`$ bounds and (9) persist
for fixed linear combinations.

## 2. Characterizing the response by small parameters

For clarity, let $`d\nu`$ denote the joint spectral measure against $`f`$,
of mass $`\|f\|^2=O(1)`$. We show that no subsequence violates (21),
taking $`\|f\|^2`$ convergent and bounded below by a positive constant.
Otherwise any subsequence tending to zero mass gives (21) directly.
Normalize to a probability measure in the argument below.

For any fixed number of indices, possibly varying with the subsequence,
the joint exponential moments of the corresponding $`X_j`$ differ by
$`o(1)`$ from those of $`\sqrt2 B(H_j/L)`$ at every fixed vector of
real parameters. Indeed (10) applies, with each $`\lambda_i`$ the
sum of the parameters for $`j\ge i`$ divided by $`\sqrt L`$. The
linear terms cancel upon centering up to $`o(1)`$ since
$`\sum_i |C_i-H_i+H_{i-1}|\ll L^{-3}`$. The quadratic terms are
exactly the logarithmic Gaussian exponential moments by independent
increments. Consequently along any further subsequence where these
Gaussian covariances converge we have joint weak convergence to the
corresponding centered Gaussian law. One may use tightness by the
two exponential tails on each coordinate, then pass all exponential
moments to weak limits using their bounds at twice the argument
and apply uniqueness. This also treats singular limiting covariances.

## 3. Controlling all stages

Uniformly for $`i<j`$ we have

```math
\mathbb E_\nu |X_j-X_i|^4
  \ll \left((j-i)/n+1/L\right)^2. \tag{22}
```

Here the expectation is normalized. Indeed apply (10) to
$`S_{\le j}-S_{\le i}-2(H_j-H_i)`$ with both signs at parameter
$`1/(8\sqrt{1+H_j-H_i})`$. The resulting moments are bounded and
$`H_j-H_i\le L(j-i)/n+O(1)`$. The same bound holds for the Gaussian
increments. For $`(j-i)/n\le 2/L`$ the argument also gives

```math
\Pr_\nu\{|X_j-X_i|\ge v\}
  \ll \exp(-c v\sqrt L)
  \qquad (v>0)
```

for a fixed $`c>0`$, likewise for the Gaussian variables.

Partition $`[0,1]`$ dyadically, classifying index $`j`$ by $`j/n`$.
At depth $`k`$ use the least index in each cell, with $`1`$ assigned
to the last cell. For $`k\le \lfloor\log_2 L\rfloor`$ all cells
are occupied. By (22) the maximum discrepancy in either process
between the chosen entries in a child at depth $`k`$ and its parent
has expected value $`O(2^{-k/4})`$. Indeed the fourth moment of this
maximum is bounded by the sum of $`2^k`$ bounds $`O(2^{-2k})`$.
At the last depth the maximum over all indices of the change to
their cell representatives is $`o(1)`$ in expectation by the
exponential tails and $`n=O(L^2)`$.

Consequently for either process replacing all entries in every
cell at fixed depth $`k_0`$ by their chosen entry changes the
expected test in (20) by $`O(2^{-k_0/4})+o(1)`$. The maximum and
$`\Psi`$ are both 1-Lipschitz for uniform errors. We keep **all**
the deterministic offsets $`d'_j`$, which amounts to using their
minimum on each cell. They are uniformly bounded since (4) and
$`H_n-H_j\le L-t_j+O(1)`$ imply $`t_j-H_j\le M\sqrt L+O(1)`$,
and $`H_j\le t_j`$.

For fixed depth the resulting expected tests agree up to $`o(1)`$
by §2, taking subsequences to make the finitely many offsets and
covariances converge if needed. Let the depth tend to infinity.
This proves (21).
