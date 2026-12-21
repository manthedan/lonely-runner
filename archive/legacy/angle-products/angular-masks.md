# Three arithmetic masks on a two-dimensional torus

[Main results and proof index](README.md)

Use positive integers $`N\to\infty`$ and at most $`N`$ distinct nonzero integral rows $`X\in\mathbb Z^2`$. Write $`X=k_X P_X`$ with $`k_X`$ a positive integer and $`P_X`$ primitive. For uniform $`t\in\mathbb T^2`$ a hit means

```math
X\cdot t=m_X+x_X,\qquad |x_X|\le r_X/N
```

with $`r_X\in[0,K]`$ for fixed $`K`$. The integer $`m_X\bmod k_X`$ at a hit is well defined. Use a mask $`0\le f_X(m_X)\le1`$ depending only on $`\gcd(m_X,k_X)`$, with mean $`\alpha_X`$ on a complete set of residues. Take one representative primitive orientation per line, replacing rows by their negatives if needed when comparing centers. Require that within each line, at each center $`m_X/k_X`$ modulo one, at most one row has a positive mask.

Take measurable scores between zero and one on ordered triples from three distinct lines. Require three hits, upper bound the score by the product of the three masks, and impose a fixed bound on the sum over completions at fixed time and fixed labels in any two positions.

**Theorem.** Suppose the number of rows on each line is uniformly $`o(N)`$ and

```math
\#\{X_1+X_2=X_3+X_4\}=o(N^3).
```

Then for any family $`\mathcal T`$ of such triples

```math
\sum_{\mathcal T}\mathbb E\,\mathrm{score}
  \le\sum_{\mathcal T}\frac8{N^3}\prod_{i=1}^3 r_i\alpha_i+o(1). \tag{1}
```

The heights of the rows are unrestricted. Throughout, lines are through zero.

## 1. Integer levels

For each triple use its primitive normal $`a`$ as in [the inverse theorem](angular.md), and put $`L=H/N`$. The integer

```math
\ell=\sum a_i m_i=-\sum a_i x_i
```

is well defined. The total of the scores supported at $`\ell=0`$ is $`o(1)`$ by the [central estimate](../central-unbounded/README.md#2-a-raw-estimate). Here are details of the reduction.

For just this part first maximize the sum of the scores at each time using only the stated pointwise requirements and the central condition. We may use a Riemann integrable maximizer. The possible linear programs are constant on each cell of a finite decomposition by lines, so fix a maximizer per open cell and use zero on the null boundary. We may replace rows by their negatives individually throughout to arrange that each is positive in lexicographic order. If this creates repetitions keep just one, since repeated rows after sign change have identical gcd classes at all their hits and disjoint positive masks on those classes. Equivalently, add their masks, take the larger radius, and transfer their scores to the merged label. The sum at fixed time is unchanged, and for fixed labels in two positions only the original pair with positive masks can contribute. Sparsity persists on sign changes by the $`L^4`$ triangle inequality on the two-torus for the exponential sums of the two sublists.

Now put $`t=(A\tau,\tau)`$ modulo one, using an arbitrarily large integer $`A`$. The measures tend weakly to Haar by integration of characters. For fixed $`N`$ all speeds $`A X^{(1)}+X^{(2)}`$ are positive and distinct for sufficiently large $`A`$. Two-sum relations are precisely those of the rows, and the pair gcds between different lines divide their fixed nonzero determinants.

Choose $`A`$ making the pair heights between such lines exceed $`N^5`$ and making the integrated sum accurate to $`1/N`$. The level is unchanged on reading the three numerators at a common real lift of $`\tau`$, since changing a lift of $`t`$ alters the numerator vector by a vector orthogonal to $`a`$. Discard scalar coincidences within each triple, costing $`o(1)`$ even after summing over all triples, by the pair coincidence bound $`2K/N`$ divided by pair height. The central part of the cited result now applies, proving the assertion.

For any one triple let $`w(\ell)/N^3`$ be the probability of the three hits at level $`\ell`$ without masks. Permute so that $`|a_3|=H`$. Then

```math
w(s)=\frac1L\int_{-r_1}^{r_1}\int_{-r_2}^{r_2}
\mathbf1_{\{|Ns+a_1 y_1+a_2 y_2|\le H r_3\}}\,dy_2\,dy_1.
```

Indeed the map from $`t`$ to the three phases has image the kernel of the primitive character $`a`$ by dimension and connectedness of that kernel. Its Haar law has independent first two coordinates with $`H`$ equally weighted preimages for the last coordinate at given first two. We have support $`|s|\le3KL`$, integral $`8r_1r_2r_3`$, and supremum and total variation $`O_K(1/L)`$. In particular

```math
\sum_{\ell\ne0} w(\ell)\ll_K1,\qquad
\sum_{\ell\ne0} w(\ell)=8r_1r_2r_3+O_K(1/L).
```

## 2. The arithmetic average

Fix any common multiple $`M`$ of the $`k_i`$. Conditional on the exact signed errors $`x_i`$ at level $`\ell`$, the residues $`m_i\bmod k_i`$ have the law obtained by taking $`m`$ uniform modulo $`M`$ subject to $`a\cdot m=\ell\bmod M`$ and reducing coordinatewise. In fact every such residue vector modulo $`M`$ lifts to integers with $`a\cdot m=\ell`$, by primitivity of $`a`$. Every resulting $`m+x`$ is in the image of the real linear map given by the three rows. Changing $`t`$ by an integral vector does not alter the residues modulo the $`k_i`$. Finally, translating by each real preimage of an integral vector orthogonal to $`a`$ preserves the conditional law, by Haar invariance on the fibers. This gives transitive translations on the allowed residues, exactly as in the asserted law.

On $`\mathbb Z/k_i`$ the normalized Fourier coefficient of $`f_i`$ at a character of order $`d`$ depends just on $`d`$ by unit invariance. Denote it by $`F_i(d)`$ and put $`A_i(d)=\sqrt{\varphi(d)}|F_i(d)|`$, using zero for nondivisors. Then $`\sum A_i(d)^2\le1`$ by Parseval. Expanding the single congruence by characters gives the conditional mean product of the masks as

```math
\sum_{h\mid M} c_h(\ell)\prod_{i=1}^3 F_i(d_i),
  \qquad d_i=\frac{h}{\gcd(h,a_i)},\qquad
c_h(\ell)=\sum_{u\in(\mathbb Z/h)^\times}e^{2\pi i u\ell/h}.
```

Indeed all characters of order $`h`$ induce the displayed coordinate orders, with average zero for a coordinate order not dividing $`k_i`$. The term $`h=1`$ is $`\prod\alpha_i`$.

For $`h>1`$, the divisor formula for $`c_h`$ and cancellation of the Möbius coefficients give

```math
\begin{aligned}
  \left|\sum_{\ell\ne0}w(\ell)c_h(\ell)\right|
  &\le\sum_{d\mid h}\left|d\sum_{\ell\in d\mathbb Z,\ \ell\ne0}w(\ell)
    -\int_{\mathbb R}w\right|\\
  &\ll_K \sum_{d\mid h}\min(1,d/L)\le \tau(h)(h/L)^{1/10}.
\end{aligned}
```

For the bound by a constant when $`d>L`$ use the exclusion of zero and the support length. As $`\operatorname{lcm}(d_i)=h`$, we have $`\prod\varphi(d_i)\ge\varphi(h)`$. The usual divisor bound, or prime-by-prime comparison, shows the contribution from these terms in absolute value, after averaging over the nonzero levels with weights $`w(\ell)`$, is at most

```math
O_K(L^{-1/10})\sum_{h\mid M} h^{-3/10}\prod_i A_i(d_i). \tag{2}
```

For each prime dividing $`G=\prod_{i<j}\gcd(a_i,a_j)`$ assign it to one position with $`p\nmid a_i`$. Assign every other prime to two such positions. Decompose $`h=b_1 b_2 b_3 u_{12}u_{13}u_{23}`$ by these assignments, with $`b_i`$ the part assigned solely to $`i`$. The part of $`d_i`$ on primes assigned to $`i`$ is precisely $`b_i u_{ij}u_{ik}`$. Thus $`A_i(d_i)`$ is bounded by the square root of the sum of $`A_i(d)^2`$ over $`d`$ with prescribed such part, say $`B_i(b_i,u_{ij},u_{ik})`$. The squared sum of each array $`B_i`$ is at most one.

Drop the factors $`u_{ij}^{-3/10}`$. Sum first in $`b_i`$ by Cauchy against $`b_i^{-3/10}`$ for each $`i`$. The total cost is bounded by

```math
\prod_{p\mid G}(1-p^{-3/5})^{-1/2}
  \le \exp\left(C_0\sum_{p\mid G}p^{-1/2}\right)=W(G)^{C_0}
```

for an absolute constant $`C_0`$. The remaining sum of three arrays of squared sum at most one, each indexed by two of the three $`u`$'s, is at most one, by Cauchy first on the two arrays sharing $`u_{12}`$ and then against the third. This proves the per-triple bound on the noncentral part

```math
N^3\mathbb E\left[\mathrm{score}\cdot1_{\ell\ne0}\right]
  \le 8\prod_i r_i\alpha_i+O_K\big(\min(1,L^{-1/10}W(G)^{C_0})\big). \tag{3}
```

For $`L<1`$ or a large error use the uniform bound on unmasked nonzero levels.

## 3. Removing the exceptional triples

Fix $`\delta>0`$. For the noncentral part discard rows with $`\alpha_X<\delta`$. When the mask on such a row is at least $`\sqrt\delta`$, this costs $`O_K(\sqrt\delta)`$ by summing over pairs containing this row, using the completion cap and independence of primitive phases on distinct lines. When the mask is smaller, use the uniform bound on unmasked nonzero levels at each triple, giving the same total cost.

Among the remaining rows the error of (3) exceeds any fixed positive threshold on only $`o(N^3)`$ triples. Otherwise [the inverse theorem](angular.md) applies for a fixed sufficiently large $`C`$. Write $`TX=q/z`$ as there for $`\gg N`$ surviving rows, with $`z\asymp D`$, $`\|Uq\|\le R`$ and $`DR^2\ll N`$. The number of possible $`q`$'s is $`O(R^2)`$ by the full-rank ellipse estimate of [§5](angular.md#5-counting-candidates), and the same holds for sums of two such vectors.

If $`D`$ is bounded, fix one $`z`$ occurring $`\gg N`$ times. The $`O(N)`$ possible sums give energy $`\gg N^3`$ by Cauchy, a contradiction. Otherwise take $`D\to\infty`$. For fixed $`q`$ all the rows have one primitive direction and $`z k_X`$ equals one common positive integer $`J`$. On that phase every center of these rows is of the form $`b/J`$, with $`b`$ divisible by some $`z\asymp D`$ dividing $`J`$. The fraction of these $`b`$ modulo $`J`$ is $`o(1)`$ uniformly in $`J`$, by [the divisor window](../scale-mass/README.md). Indeed it is at most the density of integers with a divisor in that fixed-factor window.

At most one row has a positive mask at each of these centers. Each such center has weight at most $`1/k_X\ll D/J`$ in $`\sum_X\alpha_X`$ over the fixed $`q`$. Hence this sum is $`o(D)`$ uniformly per $`q`$, and $`o(N)`$ altogether. This contradicts $`\alpha_X\ge\delta`$ on $`\gg N`$ rows.

The uniform noncentral bound now gives (1) after letting $`\delta\downarrow0`$.
