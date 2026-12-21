# Volume lemma and balancing

[Main results and proof index](README.md)

## Appendix A. A lower bound on the measure of avoidance

Let $`u_i`$ be finitely many nonzero integral covectors on a torus $`\mathbb R^d/\Lambda`$, where integrality means $`u_i\cdot\Lambda\subseteq\mathbb Z`$. Give row $`i`$ an arbitrary translation $`\theta_i`$ and a forbidden arc of length $`c_i>0`$. Write

```math
D(J)=\{x:\ \|u_i\cdot x+\theta_i\|\ge c_i/2\quad(i\in J)\}
```

and take normalized Haar measure. Let $`V`$ be the full index set. Put $`s=\sum_i c_i`$.

**Volume lemma.** Suppose $`0<\rho<1`$ and for every real subspace $`U`$ of the covector space

```math
\sum_{i:u_i\in U}c_i\le\rho\dim U. \tag{A1}
```

Then, with $`j=\lfloor s/\rho\rfloor`$,

```math
|D(V)|\ \ge\ (1-\rho)^j(1-s+j\rho)\ \ge\ (1-\rho)^{s/\rho}. \tag{A2}
```

These bounds are uniform in the lattice, translations, number of rows and ambient dimension. The first bound is sharp if repeated rows and independent translations are allowed. Use $`j`$ coordinate rows of length $`\rho`$ and a further coordinate row of length $`s-j\rho`$ if positive.

### A.1. Radial normalization

For every $`\rho<\sigma<1`$ we can change coordinates invertibly, transforming the period lattice as well, so that with $`b_i=u_i/|u_i|`$ in the new coordinates,

```math
M=\sum_i c_i b_i b_i^T\preceq\sigma I. \tag{A3}
```

Here is a proof. With $`a_i`$ the initial covectors in column notation, minimize

```math
\sum_i c_i\log(a_i^T B a_i)-\sigma\log\det B
```

over positive definite symmetric $`B\preceq I`$. If a minimizing sequence approaches singularity, pass to a subsequence with convergent orthonormal eigenbases, ordering $`0<\lambda_1\le\dots\le\lambda_d\le1`$. For each $`a_i`$ take the index $`k_i`$ of its last nonzero coordinate in the limiting eigenbasis. Eventually $`a_i^T B a_i\ge C_i\lambda_{k_i}`$ with fixed $`C_i>0`$. By (A1), $`\sum_{k_i\le k}c_i\le\rho k`$. Summation by parts with increasing nonpositive $`\log\lambda_k`$ gives $`\sum_i c_i\log\lambda_{k_i}\ge\rho\log\det B`$. Consequently the objective tends to infinity at singularity. Compactness away from singularity gives a minimizer.

Using $`B^{1/2}(I-tww^T)B^{1/2}`$ at $`t=0^+`$ for every unit vector $`w`$, the nonnegative directional derivative gives

```math
\sum_i c_i \frac{(w^TB^{1/2}a_i)^2}{|B^{1/2}a_i|^2}\le\sigma.
```

Take $`u_i=B^{1/2}a_i`$ and change the period lattice by $`B^{-1/2}`$. This gives (A3).

### A.2. Quadratic minimization with an anchor

Set

```math
A=I-M\succ0,\qquad w_i=c_i/|u_i|^2.
```

For any $`y\in\mathbb R^d`$ minimize over $`x\in\mathbb R^d`$ and $`k\in\mathbb Z^V`$ the function

```math
E_{y,k}(x)=(x-y)^TA(x-y)+
  \sum_i w_i(u_i\cdot x+\theta_i-k_i-1/2)^2.
```

A minimum exists because the minimum over $`k`$ is continuous and the first term is coercive. For fixed $`k`$ the quadratic part is $`x^T x`$, so its unique minimizing point is

```math
x=Ay+\sum_i w_i u_i(k_i+1/2-\theta_i). \tag{A4}
```

At a joint minimum let $`r_i=u_i\cdot x+\theta_i-k_i-1/2`$, so $`|r_i|\le1/2`$. Changing $`k_i`$ by $`a=\pm1`$ changes the value at fixed $`x`$ by $`w_i(1-2a r_i)`$. Reoptimizing $`x`$ subtracts exactly $`w_i^2|u_i|^2`$, by (A4). Optimality gives

```math
0\le w_i(1-2a r_i)-w_i^2|u_i|^2,
  \qquad
\|u_i\cdot x+\theta_i\|=1/2-|r_i|\ge c_i/2. \tag{A5}
```

Thus each anchor has a minimizing point in $`D(V)`$.

### A.3. Passing from a point to volume

For any $`x`$ satisfying (A5), every nearest half-integer label $`k_i(x)+1/2`$ is unique since $`c_i>0`$. Solve (A4) for the anchor,

```math
Y(x)=A^{-1}\left(x-\sum_i w_i u_i(k_i(x)+1/2-\theta_i)\right).
```

For $`\ell\in\Lambda`$ the labels change by $`u_i\cdot\ell`$, so $`Y(x+\ell)=Y(x)+\ell`$ since $`I-\sum_i w_i u_i u_i^T=A`$. This gives a well-defined map from $`D(V)`$ onto the torus, surjective by (A4)–(A5).

On a bounded fundamental parallelepiped there are finitely many label vectors. On each piece the map is affine with Jacobian determinant $`(\det A)^{-1}`$. Projection modulo the lattice cannot increase the sum of their volumes. Surjectivity thus gives

```math
|D(V)|\ge\det A=\prod_{h=1}^d(1-\mu_h)
```

where $`0\le\mu_h\le\sigma`$ are the eigenvalues of $`M`$ and $`\sum_h\mu_h=s`$. Moving two entries toward the endpoints $`0,\sigma`$ at fixed sum only decreases the product. Thus the minimum has as many entries equal to $`\sigma`$ as possible, at most one further positive entry, and all others zero. Taking $`\sigma\downarrow\rho`$ proves the first inequality of (A2) by continuity. The second follows from concavity of $`\log(1-x)`$ on $`[0,\rho]`$.

### A.4. Balance at equality

Suppose the largest direction contains fewer than $`n/2`$ rows and the $`n`$ rows $`a_i`$ span their ambient space of dimension at least two. For $`d=2`$ there are positive $`w_i`$ such that, with $`Q=\sum_i w_i a_i a_i^T`$ and $`u_i=Q^{-1/2}a_i`$ in column notation,

```math
\sum_i w_i u_i u_i^T=I,\qquad w_i|u_i|^2=2/n.
```

For $`d>2`$ we can arrange $`w_i|u_i|^2>2/n`$ for every $`i`$.

Here is a proof using the determinant argument of [1]. For $`d=2`$ set $`c=2/n`$. Every nonempty proper set $`S`$ of indices satisfies $`c|S|<\operatorname{rank}(S)`$ by the multiplicity hypothesis. For $`d>2`$ the same strict inequality holds at $`2/n`$ for every nonempty set including the full set, so take $`c>2/n`$ sufficiently close to $`2/n`$. Minimize

```math
\log\det\left(\sum_i e^{t_i}a_i a_i^T\right)-c\sum_i t_i
```

over $`t_i\ge0`$. In rank two adding a common constant has no effect, so normalize $`\min_i t_i=0`$. By Cauchy–Binet the log determinant is at least the maximum of $`\sum_{i\in B} t_i`$ over bases $`B`$, up to a fixed additive constant. Taking a basis greedily in descending order shows this maximum equals $`\int_0^\infty\operatorname{rank}\{i:t_i>s\}\,ds`$. The strict inequalities give a positive multiple of $`\max_i t_i`$ as a lower bound on the objective up to a constant. A minimizer exists. Its partial derivatives are $`w_i|u_i|^2-c`$ for $`w_i=e^{t_i}`$, and are nonnegative, since the normalized rank-two minimizer also minimizes on the whole orthant. In rank two they sum to zero. This proves the assertions.

In particular in the plane $`b_i=u_i/|u_i|`$ give $`\sum b_i b_i^T=(n/2)I`$.

## Notes and reference

The least-squares and balancing steps draw on [1]. Two changes here are important for translated strips. One must count distinct directions in the crossing argument. A bounded expectation for that count need not control the expectation for individual walls. The mass transport and the bound on multiplicities along a transverse wall in Sections 11–12 address this issue.

[1] N. Alon, M. Bucić and J. Davies, [Hadwiger–Nelson problem for typical norms](https://arxiv.org/abs/2609.36220), Lemma 7 and its proof.
