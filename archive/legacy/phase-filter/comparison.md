# Separating the two real frequencies

[Main results and proof index](README.md)

Use [the joint operators](representation.md) and [the normal score](noise.md). For a possible real frequency $`t`$ the score has real part

```math
R_B(Z,t)=\frac{1}{2\sqrt H}\left(
  2\sum_{p\in S}p^{-1/2}\operatorname{Re}(Z_p p^{-it})-2H\right).
```

We compare this expression on the two vectors. The frequency of $`f`$ will be called $`s_0`$. A score at $`t`$ separated from $`s_0`$ is bounded above in probability, with a fixed upper endpoint in the limit. This is inconsistent with any nonzero finite limit on that scale under a measure from $`g`$.

## 1. The phase law of the first vector

Under the scalar joint spectral measure at $`f`$, conditionally on $`s_0`$ the high prime phases are independent, with

```math
\mathbb E[Z_p^n\mid s_0]=p^{-n/2+ins_0}
  \quad(n\ge1). \tag{14}
```

Here and below a zero vector makes the required pairing trivial. To see (14), take any fixed ratio $`j/k`$ of coprime integers with prime factors larger than all the bounded multipliers. Compute the coefficient against $`f`$ of $`U_{j/k} D_c f`$. In this calculation use the [short group inner products](../scaled-groups/groups.md#1-inner-products-from-conditional-counts), allowing the real rescaling in one position. Indeed the cross-group estimate there uses only a fixed enclosing bound on the scaled intervals and (1) of the theorem. Within a group each such prime has the integral ball vector as its finite component, since all multipliers are units there in the group coordinate. The finite scaling overlap for $`j/k`$ is therefore $`(jk)^{-1/2}`$. The remaining coefficient is that of $`D_{cj/k}`$ against $`f`$. This holds for every $`c>0`$, so uniqueness of Fourier transforms followed by determination by all finite phase monomials proves (14). In particular $`Z_p p^{-is_0}`$ have a law independent of $`s_0`$. No uniformity in growing integral dilations is needed for this spectral calculation.

## 2. Two maximal estimates

We detail the estimates, including frequencies near $`s_0`$ to allow approximation later. Write $`u=t-s_0`$, $`Z_p'=Z_p p^{-is_0}`$, and

```math
S_B(u)=2\sum_{p\in S}p^{-1/2}
\operatorname{Re}(Z_p' p^{-iu}).
```

Use the law of (14), with (6) of [the representation](representation.md#2-marker-data). For each fixed compact set $`K`$ away from zero and for a constant $`C_1`$ depending only on the constant in (6),

```math
\Pr\left(\sup_{u\in K} \frac{S_B(u)-2H}{2\sqrt H}>C_1\right)=o(1).
\tag{15}
```

Also for any fixed $`\lambda,\epsilon>0`$,

```math
\mathbb E\sup_{u\in\mathbb R}
  \frac{\exp(\lambda (S_B(u)-2H)/(2\sqrt H))}
{(1+|u|)^\epsilon}\ll_{\lambda,\epsilon,C}1 \tag{16}
```

for all sufficiently large blocks.

For the details use the real prime sum upper bound

```math
\operatorname{Re}\sum_{p\le B}p^{-1+iu}
  \le \log(2+|u|+1/|u|)+O(1)\qquad(u\ne0).
```

Indeed replace the real exponent by $`-1-1/\log B`$, inserting the missing tail and adjusting the initial terms at bounded total cost by Chebyshev's estimate. The Euler product gives the logarithm of the absolute zeta value up to bounded error. Compare the defining series with its integral on $`[1,\infty)`$ at cost $`O(1+|u|)`$ by the integral of the derivative. This proves the bound. We also use $`\sum_{p\le B}1/p=\log\log B+O(1)`$, obtained by the same comparison at zero with the changed exponent.

For a subsum over a set $`E\subset S`$, with reciprocal mass $`H_E`$, write $`S_E`$ for the corresponding score. Taylor expansion using (14) gives

```math
\log\mathbb E\exp S_E(u)
  =H_E+2\operatorname{Re}\sum_{p\in E}p^{-1-iu}+O(1).
```

The total cubic error is bounded by the sum of $`O(p^{-3/2})`$. Under the probability tilted by $`\exp S_E(u)`$ the variables are still independent with first moments $`O(p^{-1/2})`$. Thus the mean and standard deviation of $`S'_E(u)`$ have size $`O(\log B)`$ by Chebyshev's estimate and partial summation. The fundamental theorem of calculus now gives, for an interval $`I`$,

```math
\mathbb E\sup_I\exp S_E
  \ll (1+|I|\log B)\sup_I\mathbb E\exp S_E. \tag{17}
```

For $`E=S`$ and finitely many fixed intervals covering $`K`$ away from zero the last bound is $`O_K(\exp(2H+3L))`$, since $`\log\log B=H+L+O(1)`$. This proves (15). On each unit interval $`[k,k+1]`$ outside $`(-1,1)`$ the bound is $`O((2+|k|)^2\exp(2H+3L))`$.

For $`|u|\le1`$, divide into ranges

```math
e^{-j-1}\le |u|\le e^{-j},
  \qquad 0\le j<j_*=\lceil\log\log B\rceil,
```

and a final central range $`|u|\le e^{-j_*}`$. At each $`j`$ take the prefix $`E_j`$ with $`\log p\le e^j`$ and the remaining suffix. On the stated range the real part of the full prefix sum of $`p^{-1-iu}`$ through this cutoff is $`j+O(1)`$ by the prime harmonic estimate and

```math
\sum_{\log p\le e^j} (u\log p)^2/p=O(1).
```

Thus on the noncentral ranges the suffix sum over the retained primes has real part at most $`L+O(1)`$ by the preceding upper bound. Its harmonic mass $`H'`$ is at least $`\log\log B-j-L-O(1)`$. Applying (17) separately on the two intervals of the range gives

```math
\mathbb E\sup \exp(S_{S\setminus E_j}-2H')
  \ll \exp(3L).
```

The final central range has no suffix.

At zero the prefix sums $`S_{E_j}(0)-2H_{E_j}`$ are partial sums of independent centered terms bounded by $`4/\sqrt p`$. Their maximum divided by $`\sqrt H`$ has uniformly bounded positive exponential moments of every fixed order. For example, apply the exponential maximal inequality to the partial sums with coefficient $`a/\sqrt H`$. The terminal exponential mean is bounded by $`\exp(O_a(1))`$ by independence and the centered Taylor bound, and $`a`$ can be arbitrarily large. In addition

```math
\mathbb E\exp\!\left(\sup_{|u|\le e^{-j}}
  |S_{E_j}(u)-S_{E_j}(0)|\right)\ll1.
```

Bound the difference by the integral of the absolute derivative, then apply Jensen on this interval. The scaled derivative $`e^{-j}S'_{E_j}`$ has bounded mean and bounded exponential moments of both signs at any fixed coefficient, by the independent centered bound and $`\sum_{\log p\le e^j}(\log p)^2/p\ll e^{2j}`$.

Taking maxima over the $`O(1+H)`$ ranges now gives

```math
\mathbb E\sup_{|u|\le1}
\exp(\lambda(S_B(u)-2H)/(2\sqrt H))\ll_{\lambda,C}1.
```

Indeed use Hölder for the three pieces. For the prefix difference and suffix first bound the exponential of their maxima by the sum of exponentials at coefficient one, then take a power $`O_\lambda(1/\sqrt H)`$ by concavity. This costs at most $`\exp(O_{\lambda,C}(1))`$. For the unit intervals outside this range use the earlier estimate with $`(2+|k|)^2`$. Take any fixed power $`q>2/\epsilon`$ of the left supremum in (16), and use the sum of the $`q`$-th powers of the weighted interval suprema. Their expectations are bounded by a constant times $`(2+|k|)^{-q\epsilon+q\lambda/\sqrt H}`$ by concavity. This proves (16).

## 3. Localization

For $`0<\epsilon<1/2`$ put $`W(t)=(1+|t|)^\epsilon`$ in this section only. Both original vectors have finite norm with this weight in the real frequency. Indeed the squared difference estimate in [Representation §1](representation.md#1-vectors-and-actions) implies a spectral tail bound $`O(1/M)`$ for $`|t|\ge M`$ by averaging $`\|(D_{e^u}-1)b\|^2`$ on $`0\le u\le1/M`$. The averaged squared multiplier is bounded below there. Dyadic summation gives the weighted norm claim.

For multipliers $`\phi(t),\psi(t)`$ in the two real spectra, with finite weighted vector norms, we have uniformly on the blocks

```math
|\langle C_0 e^{\lambda A}\psi(t)g,\phi(t) f\rangle|
  \ll_{\epsilon,\lambda,C}
\|W\psi(t) g\|\ \|W\phi(t) f\|. \tag{18}
```

To check this, move $`C_0`$ to the second slot and use Cauchy–Schwarz in the joint spectral theorem, including the weight $`W`$ on the first vector. On the second vector the squared multiplier remaining is bounded by

```math
\sup_{t\in\mathbb R}
  \frac{\exp(2\lambda R_B(Z,t))}{W(t)^2}.
```

This depends only on $`Z`$ at the permitted primes. Its integral against the spectral measure of $`C_0^*\phi(t) f`$ is at most four times that against the measure of $`\phi(t) f`$ since $`C_0`$ commutes with the prime actions and has norm at most two. Now use $`W(t-s_0)\le W(t)W(s_0)`$ and (16) conditional on $`s_0`$.

Consequently (12) of [the exponential calculation](tilt.md) holds with $`\psi(t)g,\phi(t)f`$ in the two slots, respectively. Approximate each multiplier in the weighted norm by linear combinations of $`c^{it}`$ for rational $`c>0`$, which are dense by continuity and uniqueness of Fourier transforms for finite measures. Bound the errors by (18) and the operator bound on the unweighted side.

## 4. Off the diagonal

Suppose the two multipliers have disjoint compact supports $`I_g,I_f`$. Use the finite complex joint spectral measure

```math
M(E)=\left\langle 1_E(Z,t)\psi(t)g,\ C_0^*\phi(t)f\right\rangle.
```

Its total variation is supported where $`t\in I_g`$. Under $`|M|`$ the mass where $`R_B(Z,t)>C_1`$ tends to zero. Indeed majorize the event by the supremum over $`I_g`$, depending only on the phases. Under $`\phi(t)f`$ this event has vanishing mass by (15) with $`K=I_g-I_f`$. It therefore has vanishing mass under $`C_0^*\phi(t)f`$, then under $`|M|`$ by Cauchy–Schwarz.

On the other hand $`|M|`$ is itself the spectral measure of a vector $`F(Z,t)g`$, using the square root of its Radon–Nikodym derivative relative to the measure of $`g`$. Such a derivative exists by the spectral projection definition. By [the Gaussian component lemma](noise.md), any vague limit of the distributions of $`R_B=\operatorname{Re}A`$ under this measure is zero or has full support. It must be zero since it is supported on $`(-\infty,C_1]`$. Thus $`R_B`$ tends to minus infinity in $`|M|`$ measure, using vague compactness and the upper-tail bound.

The multipliers $`e^{\lambda A}`$ are uniformly integrable with respect to $`|M|`$. Indeed the same weighted Cauchy–Schwarz argument as in (18) gives a uniform bound on $`\int\exp(2\lambda R_B)\,d|M|`$, with doubled coefficient. Hence $`\int e^{\lambda A}\,dM\to0`$. The identity extended from (12) gives $`M(\mathrm{all})=0`$, or

```math
\langle C_0\psi(t)g,\phi(t)f\rangle=0
  \quad\text{for disjoint compact supports}.
```

The same holds for disjoint Borel supports of bounded multipliers by inner regularity of the finite real spectral measures.

Partition the real frequency into finitely many Borel cells and multiply both vectors by the same function of modulus one constant on each cell. Only equal-cell terms can contribute, so the pairing is unchanged. Approximate $`c^{it}`$ by such functions. Thus $`\langle C_0D_c g,D_c f\rangle=\langle C_0 g,f\rangle`$ for every $`c>0`$. Sending $`c\to\infty`$ in (8) gives zero. By (7) this proves (3) under (4).
