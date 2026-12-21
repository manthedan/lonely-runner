# Random phases with an arithmetic restriction

[Main results and proof index](README.md)

This proves Theorem 4. Write $`\Theta=(\Theta_i)_{i=1}^n`$ for the random phases on $`\mathbb T^n`$, with uniform marginals and independent pairs. Suppose its law is invariant under $`\Theta\mapsto\Theta+t b`$ for every $`t\in\mathbb T`$, for a fixed integer vector $`b`$ with all coordinates nonzero. Write

```math
\widehat\mu(j)=\mathbb E\exp(2\pi i j\cdot\Theta),\qquad
E_{\mathrm{tor}}(\Theta)=
  \#\{i,k,l,m:\Theta_i+\Theta_k-\Theta_l-\Theta_m\in\mathbb Q/\mathbb Z\}.
```

Assume $`\mathbb E E_{\mathrm{tor}}(\Theta)\le N^{3-\kappa}`$ and $`n\le N`$.

For $`j`$ supported on exactly three indices, with $`\|j\|_\infty\le N^2`$ and $`\widehat\mu(j)\ne0`$, assume the three entries have a perpendicular nonzero integer vector of norm $`\le T=N^{o(1)}`$, and

```math
|\widehat\mu(j)|
  \le \Pr(j\cdot \Theta=0\bmod1). \tag{12}
```

The vector condition is automatic for common rotation, since the three entries must sum to zero. A sufficient condition for (12) is that the real parts at positive multiples $`l j`$ are all at least $`|\widehat\mu(j)|`$. Indeed their Cesàro averages tend to the right side by the geometric series and bounded convergence.

## 1. Sampling the arithmetic

Pass samplewise to the images of the angles in $`\mathbb T/(\mathbb Q/\mathbb Z)`$, a rational vector space. Almost surely all are nonzero and every pair is rationally independent. This follows by applying the pair law to the countably many possible integer relations modulo torsion. The energy of the sampled list in the vector space is $`E_{\mathrm{tor}}`$.

Except on a set of probability at most $`N^{-\kappa/2}`$, that energy is at most $`N^{3-\kappa/2}`$. Thus by [the tag estimate](relations.md#1-upper-bounds), the expected sum of $`1/h`$ over sampled normals with a tag of norm at most $`T`$ is $`O(N^{2-\delta})`$ for some $`\delta>0`$. Here every tag is proper by pairwise independence, and we used the general $`T^4 N^{2+o(1)}`$ bound on exceptional samples.

## 2. Factorial moments

Let $`X`$ count phases in arbitrary deterministic intervals of length $`2/N`$, one interval per coordinate. Write $`m=2n/N`$. By the marginal and pair laws

```math
\mathbb E X=m,\qquad
\mathbb E(X)_2=m^2+O(N^{-1}).
```

Use the nonnegative upper polynomials from [the smoothing argument](transfer.md#2-smoothing-and-three-nonzero-frequencies) with degree $`\le N^2`$ and border $`N^{-3/2}`$, taking a sufficiently high fixed power. Each has mean $`2/N+O(N^{-3/2})`$ and coefficients $`O(\min(1/N,1/|j|))`$ at nonzero $`j`$.

In the ordered products at three different coordinates only the constant term and the terms with all three entries nonzero can contribute by pairwise independence. For the latter use (12) and sum the absolute costs samplewise. Whenever $`j\cdot\Theta=0\bmod1`$, the primitive direction is a sampled normal on the three labels modulo torsion. We need include only the normals with the indicated tag. The two shorter frequencies cost $`O(N^{-1})`$ each and the largest costs $`O(1/(|l|h))`$ at the $`l`$-th multiple. Thus each normal costs $`O(\log N/(N^2h))`$ in total. Taking expectation gives

```math
\mathbb E(X)_3\le m^3+O(N^{-\delta'})
```

for some $`\delta'>0`$ depending only on $`\kappa`$. There is no need for independence of different triples.

## 3. Displacement

Apply [the counting argument](phase.md#3-counting-changes) to individual coordinates with $`X`$ in place of $`Y`$. Use the displacements $`tb`$, which preserve the law by assumption. The average expected number of changes over $`t`$ is $`2m(1-2/N)`$ since $`b_i\ne0`$ for all $`i`$. For the displacement giving exactly $`1/2`$ in expectation the second factorial moment of changes is at most $`1/4`$ by pair independence. Thus the same proof gives

```math
\Pr(X=0)\ge1/72-O(N^{-\delta'})
```

after decreasing $`\delta'`$ if needed.
