# LEM_ROUGH_PENCIL

[LEM_ROUGH_PENCIL](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_ROUGH_PENCIL].** Let $`G_r=\mathbb Z/R_r`$ with least prime factor of $`R_r`$ tending to infinity (allow $`R_r=1`$). For distinct fixed rationals $`\lambda_i=n_i/m_i`$ in lowest terms with $`m_i>0`$, $`i=1,2,\ldots`$, take arbitrary functions $`b_{r,i}:G_r\to[0,1]`$, zero if $`m_i`$ is not invertible. Interpret their shifted evaluations as zero in that case. Write $`\mu_{r,i}`$ for their means and let $`a,b`$ be independent uniform elements of $`G_r`$. Suppose

```math
\lim_{k\to\infty}\limsup_{r\to\infty}\sum_{i>k}\mu_{r,i}=0,\qquad
\mathbb E_{a,b}\prod_{i\ge1}\left(1-b_{r,i}(a+\lambda_i b)\right)\to0.
```

Then

```math
\mathbb E_a\inf_{i\ge1}(1-b_{r,i}(a))\to0. \tag{1}
```

The same assertion holds on $`\prod_{p>P_r}\mathbb Z_p`$ for $`P_r\to\infty`$ with Haar measure, under the same convention about $`m_i`$.

2. **Step 2 [uses 1].** It suffices to work along convergent subsequences of all finite tests and individual means, with limits $`\mu_i`$. The tail condition gives $`\sum_i\mu_i<\infty`$, and truncating either displayed expectation to $`i\le k`$ costs at most the tail. For the product of $`p`$-adic factors one may therefore first restrict to slowly growing finite prefixes and approximate their functions in total $`L^1`$ error $`o(1)`$ by functions of one finite cyclic quotient, including each fixed prefix eventually. The error estimates use uniformity of every $`a+\lambda_i b`$.

3. **Step 3 [uses INPUT_RAY_MARKS].** Represent the two finite tests on a **new** sequence of ordinary marked lattices. For a scale $`N`$ use columns $`(j/N,N(jt+\ell))`$ with time uniform modulo $`N!`$. Give each signed index $`j`$ the colors

```math
g_{r,i}(j)=b_{r,i}(m_i^{-1}j\bmod R_r)
```

with the zero convention. For **each** fixed positive integer $`g`$ read color $`i`$ at the integral basis position $`g v_i=g(m_i,n_i)`$ for the shifted test and $`g v'_i=g(m_i,0)`$ for the unshifted test. Use local real frame charts with injective projection modulo integral basis changes. Take countably many such charts covering all real frames, allowing the indicated basis in each lift. In the limit ordinary Haar measure has smooth positive density there.

4. **Step 4 [uses 3].** For each fixed $`r`$, as $`N\to\infty`$ the first row of the original indices of the chart basis modulo $`R_r`$ is uniform on primitive rows, independently of the real frame. One may impose simultaneously any fixed principal level coprime to $`R_r`$, with independent row at that level, by [ordinary frame convergence](../../archive/legacy/shifted-diagonal/transport.md#1-reading-a-horizontal-index) and CRT. Choose one sufficiently large $`N=N_r`$ per $`r`$ by diagonalization on continuous ordinary tests and finite color moments. Each fixed principal level is eventually coprime to $`R_r`$. Uniform primitive rows modulo $`R_r`$ differ in total variation from uniform $`(a,b)`$ by at most $`\sum_{p\mid R_r}p^{-2}=o(1)`$. Multiplication of both row entries by each fixed $`g`$ eventually preserves uniformity. Thus in a joint limit for each fixed $`g`$ and chart the two lists of observed colors have, conditionally on the ordinary frame including all its levels, the same joint law as the limiting shifted and unshifted lists in Step 1.

5. **Step 5 [uses 3–4, INPUT_RAY_MARKS].** By the [same transport input](../../archive/legacy/shifted-diagonal/transport.md#1-reading-a-horizontal-index), include the countable family of coefficient observations in a further subsequence. The color at $`v`$ of positive horizontal coordinate has conditional mean

```math
h_i(x_v,J_v,R_v z)
```

given ordinary frame and coefficients $`z`$. Here $`x_v`$ is real horizontal, $`J_v`$ the original profinite index, $`R_v`$ restriction to the line variable with parametrization $`w\mapsto wv`$, including integral multiplication at nonprimitive $`v`$. These are the same functions at $`g v_i,g v_i'`$ for all $`g`$. Colors at distinct primitive directions are conditionally independent. Use rational level sets of the bounded colors for the bit statement, including signed arguments by also using the colors $`g_{r,i}(-j)`$ at positive $`j`$ and reading $`-v`$ for $`x_v<0`$. Zero coordinates are null in the chart. The marginal law of each individual restriction $`R_v z`$ for nonzero $`v`$ is coefficient Haar law conditional on ordinary data.

6. **Step 6 [uses 1–5].** Write $`H_i,H'_i`$ for the conditional means at $`g v_i,g v_i'`$ respectively. Given just the ordinary data each has mean $`\mu_i`$ by Step 4. Since the shifted primitive directions are distinct, conditional independence and bounded convergence give

```math
\prod_i(1-H_i)=0\quad\text{almost surely}.
```

Also $`\sum_i H_i`$ is finite almost surely, so at least one $`H_i`$ is exactly one.

7. **Step 7 [uses 4–6].** The key is to approximate *unrestricted* first indices when aligning the second index with zero. Draw $`\alpha`$ uniform in $`K=\widehat{\mathbb Z}`$ and $`\gamma`$ independently uniform on $`L!K`$, for fixed $`L`$. Let $`g`$ be their positive integer gcd. This is finite almost surely since the joint law is absolutely continuous and $`\sum_p p^{-2}<\infty`$. Use the primitive ordinary row $`(\alpha/g,\gamma/g)`$. Conditional on $`g`$, its law is absolutely continuous relative to primitive row law by scaling Haar measure on $`(gK)^2`$ and then restricting. Use the usual conditional law of the remaining profinite entries. Independently of $`\alpha,\gamma`$, take $`s`$ uniform on $`[1,2]`$, $`u`$ uniform on $`[-1/L,1/L]`$ and an independent uniform lower-left coordinate in $`[0,1]`$. Use real top row $`(s/g,u/g)`$, completing to determinant one. For each $`g`$ these laws are absolutely continuous on real frame lifts, so (4–6) apply by countable chart decomposition. In particular the conditional means $`H_i`$ have sum of expectations beyond $`k`$ equal to $`\sum_{i>k}\mu_i`$, uniformly in $`L`$.

8. **Step 8 [uses 7, INPUT_FIBER_TILT].** At the first $`k`$ pairs, for sufficiently large $`L`$ the two inputs to $`h_i`$ are

```math
(m_i s+n_i u,\ m_i\alpha+n_i\gamma,\ R_{g v_i}z),\qquad
(m_i s,\ m_i\alpha,\ R_{g v'_i}z).
```

The first two arguments tend together, in real and profinite topology. Their marginal laws after averaging over $`g`$ are bounded by a fixed multiple, depending only on the list, of Lebesgue times Haar on a compact set. Indeed $`m_i\alpha`$ has density bounded by $`m_i`$. Approximate $`h_i`$ there in $`L^1`$ by continuous functions of these arguments and one common finite stage of the one-variable coefficients, using Haar in that variable.

9. **Step 9 [uses 8].** Use [Diagonal Frames §3](../../archive/legacy/diagonal-frames/diagonal.md#3-concentrating-a-coefficient-fiber) in the chosen two-variable stage. In scaled logarithm coordinates keep the pure first-variable entries independent uniform on $`[0,1)`$, and take all remaining entries independent uniform on $`[0,\xi)`$. This absolutely continuous tilt retains the entire law of each individual restriction at every primitive position with nonzero first component, given ordinary data. The cited kernel argument includes all finer levels. It therefore retains the law at integral multiples by substitution and extends to negative first components by sign. For each $`g`$ choose $`\xi>0`$ sufficiently small that the finite-stage evaluations at $`g v_i,g v'_i`$ are uniformly close for $`i\le k`$, by continuity on a compact coordinate cube. Dependence on $`g`$ is harmless since the displayed marginal bound in Step 8 holds **after** mixing and is unchanged by the tilt.

10. **Step 10 [uses 6–9].** Thus the mean of $`\sum_{i\le k}|H_i-H'_i|`$ can be made arbitrarily small. Step 6 and absolute continuity give

```math
\mathbb E\min_{i\le k}(1-H_i)\le
  \Pr(\exists i>k:\ H_i=1)\le\sum_{i>k}\mu_i.
```

For the unshifted list, the expectation of the minimum of the first $`k`$ color complements is at most $`\mathbb E\min_{i\le k}(1-H'_i)`$ by conditioning. Its value is the subsequential limit of the finite $`G_r`$ expectation by Step 4 and preservation of the **whole** unshifted list law by the tilt. Indeed all these colors are on the same primitive line, and all their conditional joint moments use that one restriction by Step 5. Let the comparison error go to zero and then $`k\to\infty`$ to obtain (1).
