# A small generating set from random anchors

[Main results and proof index](README.md)

Consider a weighted family of triples of distinct vertices on a finite set $`V`$, with $`n=|V|\ge3`$, and positive vertex masses $`\nu_v`$ of sum at most three. Multiple edges are allowed. Assume for some $`0<\delta<1/10`$ that

* each vertex $`v`$ belongs to edges of total weight at least $`\delta\nu_v`$,
* at every distinct pair $`u,v`$ the sum over incident triples is at most $`\nu_u\nu_v`$.

Assign to each positive edge $`e`$ an equation

```math
\sum_{v\in e} a_{ev}Y_v=0,\qquad
0<|a_{ev}|\le H,\quad a_{ev}\in\mathbb Z
```

with $`H\ge2`$. We will give rational vectors $`X_v/Q_v`$, with integral numerators and positive integer denominators, such that the full solution space over $`\mathbb Q`$ consists of the assignments

```math
Y_v=f(X_v/Q_v)
```

for linear functionals $`f`$. In particular all the vector equations hold identically. For

```math
L=\delta^{-1}\log(2n/\min_{v\in V}\nu_v)
```

the dimension is $`O(L^2)`$ and

```math
\log\max_v(\|X_v\|_\infty+Q_v)\ll L^4\log H. \tag{1}
```

The dependence on $`n`$ is only logarithmic in each size bound on bits. The construction also works if further homogeneous equations of at most three terms with the same coefficient restrictions are imposed. In that case the vector representation uses the smaller solution space.

## 1. Sampling the graph

For each vertex $`x`$ form a graph on $`V`$ by taking $`(u,v)`$ of weight $`w_e`$ from each edge $`e=\{x,u,v\}`$, summing repeated weights. Divide all graph weights by $`\nu_x`$. The weighted degree at $`u`$ is then at most $`\nu_u`$. Use the real inner product with vertex masses $`\nu`$, and the self-adjoint graph Laplacian $`A_x`$ with quadratic form

```math
\sum_{e=\{x,u,v\}}\frac{w_e}{\nu_x}(f(u)-f(v))^2.
```

The degree bound gives $`0\le A_x\le 2I`$.

Take independent anchors $`x`$ of law $`\nu/\sum\nu`$. The mean graph has edge weight at most $`\nu_u\nu_v/\sum\nu`$ per pair and degree at least $`2\delta\nu_u/\sum\nu`$. Hence on each set $`S`$ of mass at most $`\delta`$, the mean cut out of $`S`$ has weight at least $`\delta\nu(S)/3`$.

There is a sample of $`k=O(L^2)`$ anchors whose averaged operator differs from the mean by at most $`\delta/6`$ in norm. For an elementary proof take $`r=\lceil\log(2n)\rceil`$ and $`k=\lceil(100r/\delta)^2\rceil`$. Write $`Z_i=A_{x_i}-\mathbb E A_x`$, of norm at most two. Expand the expected trace of $`(\sum_i Z_i)^{2r}`$. Every term involving a singleton index vanishes by independence and centering. The remaining words use at most $`r`$ indices, numbering at most $`k^r r^{2r}`$ by choosing an ordered list allowing repetitions and encoding with it. Each trace has modulus at most $`n 2^{2r}`$. Thus some sample has

```math
\left\|k^{-1}\sum_i Z_i\right\|
  \le 2 n^{1/(2r)}r/\sqrt{k}<\delta/6,
```

by the even trace bound on the operator norm.

For this sample, testing indicators gives outward cut at least $`\delta\nu(S)/6`$ in the averaged graph whenever $`\nu(S)\le\delta`$. As each degree is bounded above by the vertex mass, the external neighborhood has mass at least $`\delta\nu(S)/6`$. In particular each component has mass greater than $`\delta`$.

In any component, balls about any initial vertex exceed mass $`\delta`$ after $`O(L)`$ steps, by this geometric growth while mass is at most $`\delta`$. A shortest path admits disjoint balls of this radius about vertices spaced twice the radius plus one apart. There are fewer than $`3/\delta`$ such balls. The graph diameter in each component is therefore $`O(L^2)`$.

## 2. Relations on the generators

Keep the sampled anchors and one root vertex per component as scalar variables. There are $`s=O(L^2)`$ such variables, counting a vertex just once. For every other vertex follow a shortest path from its root, or just the final segment starting at the last sampled anchor on the path if present. Each step crossing a graph edge is justified by some original triple involving a sampled anchor and both ends. Express the next variable by the current one and that anchor using this equation. This gives for each vertex a linear form on the $`s`$ variables. Each step multiplies a common denominator by at most $`H`$ and the maximum size among numerators and denominator by at most $`2H`$. The resulting integer data have logarithmic sizes $`O(L^2\log H)`$.

Substitute these expressions into every equation and clear at most three denominators in each. This gives a homogeneous system on $`s`$ variables with entry sizes at most $`\exp(O(L^2\log H))`$. Conversely every solution of this system gives exactly one solution of the original equations, by the substitution formulas. Take a maximal square nonsingular minor, allowing the empty minor. Solve for its variables in terms of the others. Cramer's rule and the determinant bound give rational coefficients with a single denominator and integers of logarithmic sizes $`O(L^4\log H)`$. Substitution in the expressions of the preceding paragraph proves (1).
