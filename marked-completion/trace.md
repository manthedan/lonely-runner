# A two-sided trace estimate

[Main results and proof index](README.md)

Use (17)–(18) and the fixed sizes $`n,b,b',h`$ of [the completion](completion.md#4-the-resulting-matrix). All constants here may depend on $`C_0,C_1`$ and the fixed real tests. Write $`d_b=\binom nb`$. For an $`h`$-set $`J`$ of the $`n`$ coordinates write

```math
H_J=\bigotimes_{p\notin J}X\ \otimes\ \bigotimes_{p\in J}Y
```

with the factors placed in their original positions. Thus the matrix (17) is the sum of these matrices with phase $`e^{-i\sigma\log P(T\setminus J)}`$, restricted to the stated subset levels.

## 1. A permutation-invariant choice of subspaces

Put

```math
D_0=\begin{pmatrix}1&r_0\\r_0&r_0^2+d\end{pmatrix},
  \qquad \mathcal D=D_0^{\otimes n},\qquad
J_0=\operatorname{tr}(D_0^2)=1+2r_0^2+(r_0^2+d)^2.
```

On each of the $`b,b'`$ subset levels take the spectral projections of the compression of $`\mathcal D`$ to that level. Each such projection commutes with coordinate permutations. The number of projections at each level is at most $`n+1`$, since they are linearly independent and entries of any invariant matrix on the level depend only on the intersection size. Consider one pair of projections $`P,Q`$, with ranks $`d_P,d_Q`$, acting on the $`b,b'`$ levels respectively. Extend them by zero on the other levels when needed. Their diagonal entries on their levels are $`d_P/d_b,d_Q/d_{b'}`$. Moreover,

```math
\|P\mathcal D^{1/2}\|_{\mathrm{op}}^2\le J_0^{n/2}/\sqrt{d_P}
```

since $`P\mathcal D P`$ is scalar on $`P`$ and $`\operatorname{tr}(P\mathcal D)\le\sqrt{d_P}\|\mathcal D\|_{\mathrm{HS}}`$. The same holds for $`Q`$. We deduce

```math
\sqrt{\min(d_P,d_Q)}\ \|P H_J Q\|_{\mathrm{HS}}
  \le J_0^{n/2}
\|\mathcal D^{-1/2}H_J\mathcal D^{-1/2}\|_{\mathrm{HS}}.
```

Here $`\|\cdot\|_{\mathrm{HS}}`$ is the Hilbert–Schmidt norm. Indeed the two outside factors cost $`J_0^{n/2}/(d_P d_Q)^{1/4}`$.

The squared norms of $`D_0^{-1/2} X D_0^{-1/2}`$ and $`D_0^{-1/2} Y D_0^{-1/2}`$ are respectively $`1+2(u_0-r_0)^2/d`$ and one. This follows by triangular factorization of $`D_0`$ with first column $`(1,r_0)^\top`$ and second $`(0,\sqrt d)^\top`$. Multiplying the estimates, then summing with weight $`s^{2h}`$ for arbitrary $`s>0`$, gives

```math
\min(d_P,d_Q)\sum_{|J|=h}\|P H_J Q\|_{\mathrm{HS}}^2
  \le s^{-2h}
  \left[J_0\big(1+s^2+2(u_0-r_0)^2/d\big)\right]^n. \tag{19}
```

The summation on the right includes all subset sizes for the upper bound.

## 2. The real frequency cost

Suppose first that $`d_P\le d_Q`$. In the contribution of this pair, bound

```math
\|M P K_T Q M'\|_1
  \le \left(L\,\frac{d_P}{d_b}\sum_B s_B^2\right)^{1/2}
\|P K_T Q M'\|_{\mathrm{HS}}
  +\text{negligible error}, \tag{20}
```

where $`L=\exp(H+o(H))`$. The projections in (20) act on the subset index. To justify the inequality take $`L=\lceil (H+1)^3\log x_0\rceil`$ and project in the first real frequency interval onto the polynomials of degree below $`L`$. This projection commutes with $`M,P`$. The first factor in (20) is the Hilbert–Schmidt norm of $`M P`$ times that projection, by the diagonal formula. The product of two Hilbert–Schmidt norms bounds the trace norm.

The tail is negligible after summing over $`T`$. For each $`J`$, its first exponential has frequency at most $`n\log x_0`$. Taylor approximation of degree $`L-1`$ on the fixed interval gives error at most $`e^{-L}`$ for large $`H`$, using $`L!\ge(L/e)^L`$. By the finite rank-one expansion over $`J`$ and coordinates the trace error for one $`T`$ is at most

```math
\exp(O(H)-L)\left(\sum_B s_B^2\sum_{B'}(s'_{B'})^2\right)^{1/2}.
```

Indeed all finite dimensions, entries and the number of terms cost only $`\exp(O(H))`$. The weight sums at a fixed $`n`$ satisfy

```math
\sum_{|T|=n}\sum_{B\subseteq T,\,|B|=b}s_B^2
  \ll e^{-2H+o(1)}\frac{H^{n-b}}{(n-b)!}=:W_b \tag{21}
```

and likewise for the other side. Here and below the right hand side defining $`W_b`$ can use any fixed uniform $`o(1)`$ upper error. In fact for fixed $`B`$ cancel $`P(B)`$ in $`\kappa_T P(B)`$, use $`\prod_{p\notin T}(1-1/p)^2=e^{-2H+O(n/R+1/R)}`$, and sum over ordered prime choices for $`T\setminus B`$, dividing by $`(n-b)!`$. This proves the tail claim by Cauchy–Schwarz.

## 3. Averaging the other factor

We claim

```math
\sum_{|T|=n}\|P K_T Q M'\|_{\mathrm{HS}}^2
  \le \exp(\eta H+o(H))\,\frac{W_{b'}}{d_{b'}}
\sum_{|J|=h}\|P H_J Q\|_{\mathrm{HS}}^2. \tag{22}
```

The constant $`\eta`$ is the one in [the coincidence test](aliases.md#3-discarding-parameters-with-many-coincidences). To verify this, fix the column subset $`B'`$ of size $`b'`$ and average over $`m_0=n-b'`$ extra primes as in (21). Use independent draws with probabilities $`1/(pH)`$ on $`\mathcal B`$, keeping the extra coordinates in a specified order. We may include repetitions and primes of $`B'`$ for an upper bound on the original sum of nonnegative squares. Treat such draws as formal distinct coordinates carrying the drawn log values. Permutation invariance makes the original ordering immaterial.

Ignore the unit common phase $`e^{-i\sigma\log P(T)}`$. Write $`J=U\cup V`$ with $`U`$ in the extra coordinates, $`V\subseteq B'`$. For fixed real frequencies, the vector in this column is

```math
\sum_U e^{i\sigma\log P(U)}
\sum_{\substack{V\subseteq B'\\|V|=h-|U|}}
e^{i\sigma\log P(V)} P H_{U\cup V}Q\,\mathbf e_{B'},
```

where $`\mathbf e_{B'}`$ is the coordinate unit vector. The Gram matrix of the outer phases in the independent draws has norm at most $`(1+o(1))^{m_0}=\exp(o(H))`$, uniformly on the intervals. Indeed it is a tensor product of two by two matrices with diagonal one and off-diagonal of modulus $`o(1)`$ by [the separated-frequency prime sum (9)](aliases.md#1-two-estimates-for-primes). Thus it suffices to sum over $`U`$ the integrated squared norms of the inner sums.

For fixed $`U`$ the vectors in the inner sum have a common norm, by permutations of $`B'`$ fixing its complement. Majorize the integral in $`\sigma`$ by an absolute constant depending on the intervals times the integral against $`e^{-\sigma^2}d\sigma`$ on the line. The Fourier transform of this weight is $`\sqrt\pi e^{-t^2/4}`$. Expanding the squared norm and using [the translated version of (12)](aliases.md#2-a-weighted-coincidence-count) on successive unit intervals, we bound this integral by

```math
O((b'+1)e^{\eta H})
\sum_{\substack{V\subseteq B'\\|V|=h-|U|}}
\|P H_{U\cup V}Q\,\mathbf e_{B'}\|^2.
```

Finally the sum over all $`J`$ of these squared column norms is independent of which $`b'`$-subset is the column, again by permutation invariance. It therefore equals $`\sum_J\|P H_J Q\|_{\mathrm{HS}}^2/d_{b'}`$. Sum the original weights on $`B'`$ as in (21), giving (22).

## 4. Summation

If $`d_Q<d_P`$, reverse the roles and apply the same estimates to the adjoint. For the original roles use Cauchy–Schwarz over $`T`$ in (20), then (21), (22) and (19). Summing over the polynomial number of projection pairs and restoring $`u_0^{-b-b'}`$ bounds the contribution at the fixed sizes, apart from negligible tails, by

```math
\exp\big((1+\eta)H/2+o(H)\big)\ u_0^{-b-b'}s^{-h}
  \left(\frac{W_bW_{b'}}{d_b d_{b'}}\right)^{1/2}
  \left[J_0\big(1+s^2+2(u_0-r_0)^2/d\big)\right]^{n/2}.
```

All choices of the four positive parameters must be made **independently of $`n`$**, since the inserted coefficients were chosen in physical coordinates. We use the same parameters throughout the sum over $`n`$. In fact

```math
\frac{W_b}{d_b}=e^{-2H+o(1)}\frac{H^{n-b} b!}{n!}.
```

Sum the resulting exponential series over $`n`$, extending the scalar upper bound to all $`n\ge0`$. The result has logarithm, divided by $`H`$, at most

```math
\frac{\eta}{2}-\frac32-\log s-2\lambda\log u_0
  -\lambda(1-\log\lambda)
  +\sqrt{J_0(1+s^2+2(u_0-r_0)^2/d)}+o(1), \tag{23}
```

where $`\lambda=b/H`$ and $`0\log0=0`$. We used (14), the elementary factorial estimate and continuity on compact intervals. [The last bound](rate.md) is strictly negative uniformly for $`\lambda\in[0,C_0]`$ with suitable parameters and $`\eta`$. The remaining polynomial number of sizes costs $`\exp(o(H))`$, so the pairing vanishes in the limit at fixed $`C_0`$, then without the mass discard by sending $`C_0`$ to infinity. This proves (7), hence the theorem by [the operator reduction](incidence.md#3-reducing-the-theorem-to-the-operator).
