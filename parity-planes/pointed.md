# A rank-two open selection lemma

[Main results and proof index](README.md)

This is an application and countable variant of Gao, Geroldinger, Wang and Zeng, [v5, Theorem 4.1](https://arxiv.org/pdf/2611.24775v5#page=6). We give the argument to make explicit the difference between a strict selection on a subset and the interior test needed here.

**Lemma.** Let $`v_i`$ form a finite or countable list of nonzero vectors in a rank-two lattice, spanning the ambient plane. Let $`\lambda_i>0`$ have sum two and finite weighted first moment $`\sum_i\lambda_i\|v_i\|`$. Suppose no nonzero finite nonnegative combination of the vectors vanishes. Suppose also that every line through zero has total capacity strictly less than one. Then some finite set $`J`$ has a point

```math
\sum_{i\in J} t_i v_i\in\Gamma=\sum_i\mathbb Z v_i,\qquad 0<t_i<\lambda_i,
```

with the chosen vectors spanning the plane. One can require $`J`$ to include any prescribed finite set of indices. In particular the result applies to rational vectors with a common denominator.

Indeed, once two independent vectors have interior coefficients in a possibly infinite convergent representation with all coefficients between zero and capacity, truncate the rest to finitely many terms and adjust the two interior values to preserve the represented point. The first moment makes the error arbitrarily small. Any prescribed finite set can be retained, and any finitely many coefficients at endpoints can then be moved slightly into the interior with the same two adjustments. This proves the last assertion and explains why it suffices to find such a representation.

## 1. Long parallel segments

If a line has combined segment length exceeding one in units of its primitive vector of $`\Gamma`$, take finitely many terms there already exceeding one. Their signs along that line agree by the cone hypothesis. The remaining vectors project to the rank-one lattice quotient with combined length strictly greater than one, since the remaining capacity already exceeds one. Finitely many suffice. Their open projected sum is an interval of length greater than one and hits a lattice point. Adjust the parallel segment to hit a point of $`\Gamma`$. This gives the required representation with two independent directions in its interior. Hence suppose the combined length on each line is at most one.

## 2. The nearest-site argument

First put the directions in isotropic position. In fixed coordinates minimize

```math
\sum_i\lambda_i\log\frac{v_i^{\mathsf T} Q v_i}{\|v_i\|^2}
```

over positive definite symmetric matrices $`Q`$ with determinant one. The series converges uniformly on compact sets. On any escaping sequence pass to a subsequence whose larger eigenvalue is $`e^R`$ with $`R\to\infty`$ and whose major direction converges. A finite set of directions not perpendicular to this limit has mass $`m>1`$. Its contribution is at least $`mR-O(1)`$ and the remainder contributes at least $`-(2-m)R`$. This proves coercivity. Differentiation at the minimum gives

```math
\sum_i \rho_i v_iv_i^{\mathsf T}=Q^{-1},
  \qquad \rho_i=\frac{\lambda_i}{v_i^{\mathsf T} Q v_i},
```

since the derivative is proportional to that of log determinant and the trace fixes the proportionality constant. Differentiation is justified by locally uniform convergence of the differentiated series, bounded termwise by a constant times $`\lambda_i`$.

Use this inner product from now on. Put $`h=\frac12\sum_i\lambda_i v_i`$. At a nearest point $`x\in\Gamma`$ to $`h`$, the coordinates

```math
t_i(x)=\lambda_i/2+\rho_i\langle x-h,v_i\rangle
```

sum against the $`v_i`$ to $`x`$. Comparison with $`x\pm v_i`$ shows $`0\le t_i(x)\le\lambda_i`$, and at the lower or upper endpoint $`x+v_i`$ or $`x-v_i`$ is another nearest point, respectively. Among all nearest points and all finite integer representations $`x=\sum_i n_i v_i`$ choose one minimizing $`\sum_i |n_i|`$. Then $`n_i\ge0`$ at each lower endpoint and $`n_i\le0`$ at each upper endpoint, by the same neighbor comparison.

Replace $`t_i(x)`$ by $`(1-\epsilon)t_i(x)+\epsilon n_i`$ for small $`\epsilon>0`$. The result has every coordinate below its upper endpoint and nonnegative, with zeros only where $`n_i=0`$. The support of $`n`$ is finite, so a single $`\epsilon`$ works. If the support of these new real counts spans the plane we are done. If it spans a line, they represent a nonzero lattice point on that line since all its vectors are oriented in the same direction. But their total length there is strictly less than one in primitive units, impossible by Section 1.

If the support is empty then $`x=0`$ and all $`t_i(0)=0`$. Every $`v_i`$ is among the finitely many nearest lattice points. On an extreme ray of the pointed cone choose a vector $`w`$ in the list. The nonnegative representation $`t_i(w)`$ uses only terms on this ray. They all equal $`w`$, since $`2\langle h,v_i\rangle=\|v_i\|^2`$ on all terms. At $`w`$ each such term has coefficient $`\lambda_i`$, so this ray has mass one. That contradicts the line hypothesis and proves the lemma.
