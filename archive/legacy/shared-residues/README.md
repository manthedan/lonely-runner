# Shared prime residues along a return process

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Let $`(s_i,\lambda_i)`$ be a stationary simple point process on the real line with marks in $`K=\widehat{\mathbb Z}`$, the product of the rings of $`p`$-adic integers. Stationarity refers to real translations. Write $`\omega`$ for Haar probability on $`K`$. We assume the intensity and second factorial measure are respectively

```math
\rho\,ds\,d\omega,\qquad
(\rho\,ds\,d\omega)^{\otimes 2},
  \qquad 0<\rho<\infty.
```

Almost surely all point times are distinct. For every prime $`p`$ and residue $`r\bmod p`$, assume that keeping only the points with $`\lambda_i\equiv r\bmod p`$ and making the change

```math
(s_i,\lambda_i)\longmapsto
(s_i/p,(\lambda_i-r)/p) \tag{1}
```

gives the original law. Use the representative $`0\le r<p`$.

These are consequences of [simultaneous occupation, Corollary 2](../joint-occupancy/lattice.md#1-unit-tags) when all primes are available, forgetting the speed labels. Our argument does not require the covering condition of that corollary. It concerns actual configurations, even when no generators for their differences can be selected measurably from the translation-invariant information.

## 1. The obstruction

Write $`P_T=\sum_{p\le T}1/p`$ over primes. For three points define

```math
\sigma(i,j,k)=\liminf_{T\to\infty}
  \frac{\#\{p\le T:\lambda_i\equiv\lambda_j\equiv\lambda_k
\pmod p\}}{P_T}.
```

**Theorem.** Almost surely, for every two distinct points $`i,j`$ and every $`\delta>0`$,

```math
\lim_{R\to\infty}\frac1R
\#\{k: |s_k|\le R,\ \sigma(i,j,k)\ge\delta\}=0. \tag{2}
```

The result also holds with $`|s_k-s_i|`$ in place of $`|s_k|`$.

**Consequence.** Almost surely every affine rational line in $`\mathbb R\times\mathbb A_f`$ meets the process in a set of zero upper density on the real axis. In fact the same holds for **any** set of points whose finite marks belong to one affine rational line in $`\mathbb A_f`$. Here an affine rational line means $`a+\mathbb Q b`$ for fixed $`a,b`$ in the indicated space. This applies simultaneously to all lines, including sample-dependent ones. The process cannot lie in any finite union of such lines. In particular its displacement span has rational dimension greater than one, even on the finite coordinates alone.

Indeed by the pair law, for each pair $`i,j`$ the number of primes $`p\le T`$ at which their marks agree modulo $`p`$ is almost surely $`(1+o(1))P_T`$. To see this use independent Bernoulli variables of means $`1/p`$ for a Haar difference. The variance is at most $`P_T`$. Use Chebyshev and Borel–Cantelli along the first $`T`$ reaching $`P_T\ge n^2`$ and monotonicity in between. This passes to every observed pair by countable exhaustion of the real windows. Almost surely no two marks coincide. For any line containing two marks, all other marks in it differ from the first by rational multiples of the chosen difference. All but finitely many of its agreeing primes also work for each further mark, giving $`\sigma=1`$. This proves the consequence by (2), as the full process has real density $`\rho`$.

The density statement follows similarly from the assumed pair law. The count on $`[-R,R]`$ has mean and variance $`2\rho R`$. Use $`R=n^2`$, Borel–Cantelli and monotonicity. Centering at any fixed point of a realization preserves the resulting limit.

## 2. Changing the scale of a gap

We use an elementary prime average. For bounded measurable $`f`$ on $`(0,\infty)`$ and any two fixed bounded nondegenerate intervals $`I,J`$ of positive distance from zero in that half-line,

```math
\lim_{T\to\infty}\frac1{P_T}\sum_{p\le T}\frac1p
  \left(
  \frac1{|I|}\int_I f(t/p)\,dt
  -\frac1{|J|}\int_J f(t/p)\,dt
\right)=0. \tag{3}
```

Indeed the kernel of the first average before normalization, with $`u=t/p`$, is

```math
k_{I,T}(u)=|I|^{-1}\#\{p\le T:p u\in I\}.
```

On $`[\max(\sup I,\sup J)/T,u_0]`$ both kernels equal
$`(1+o(1))/(u\log(1/u))`$ uniformly as $`u_0\downarrow0`$ by the prime number theorem. Each kernel has integral $`P_T`$. The part below the lower endpoint has bounded mass since both kernels are $`O_{I,J}(T)`$, and the part above $`u_0`$ has bounded mass depending on $`u_0`$. This proves (3).

For a bounded measurable observation $`F`$ made on a realization with a designated ordered pair, invariant under joint real translation, write

```math
\mathbb E_I F=\frac1{\rho^2 |I|}
\mathbb E\sum_{0\le s_i<1,\ s_j-s_i\in I} F(X,i,j),
```

where $`X`$ denotes the process. This is expectation for a probability law. The starting window can have any fixed positive finite length if one divides by that length, by stationarity. There is a bounded measurable function $`f_F(t)`$ such that

```math
\mathbb E_I F=\frac1{|I|}\int_I f_F(t)\,dt.
```

Indeed the weighted measure in the gap variable has bounded density by the pair law.

Write $`D_p=1_{\{\lambda_i\equiv\lambda_j\bmod p\}}`$. When $`D_p=1`$ write $`F^{(p)}`$ for the observation in the restricted and scaled process (1) for this common residue, with the same designated points. Use zero for $`D_p F^{(p)}`$ if $`D_p=0`$. Then

```math
\mathbb E_I D_p F^{(p)}
  =\frac1p\,\mathbb E_{I/p} F. \tag{4}
```

In fact for each residue the initial window becomes $`[0,1/p)`$ and the gap interval $`I/p`$, so the scaling of the pair measure is $`1/p^2`$. Sum over the $`p`$ residues.

By (3) it follows that

```math
\frac1{P_T}\sum_{p\le T}
  \left(\mathbb E_I D_p F^{(p)}
  -\mathbb E_J D_p F^{(p)}\right)\longrightarrow0. \tag{5}
```

## 3. A finite set of witnesses

Fix $`0<\delta\le1`$, $`\epsilon>0`$ and an integer $`L\ge1`$. At a designated pair with gap $`t=s_j-s_i>0`$ consider the event $`A_{\epsilon,L}`$ that some integer $`R\ge L`$ satisfies

```math
\#\{k: |s_k-s_i|\le R t,\ \sigma(i,j,k)\ge\delta\}
  \ge\epsilon R. \tag{6}
```

This is a measurable observation. For any $`p`$ at which the pair agrees, (1) preserves the condition on time for each surviving third point. Its test on $`\sigma`$ is also unchanged, since congruences at all other primes are unchanged and $`P_T\to\infty`$. The observation $`F=1_{A_{\delta\epsilon/2,L}}`$ thus satisfies $`D_p F^{(p)}\le D_p F`$.

Under $`\mathbb E_I`$ we have $`\sum_{p\le T}D_p/P_T\to1`$ almost surely and in $`L^2`$, by the Haar pair distribution. On $`A_{\epsilon,L}`$ choose one $`R`$ in (6), and let $`m_0`$ be the number of witnesses there. It is finite and positive. For $`D_p=1`$ let $`n_p`$ count those witnesses also agreeing with the pair modulo $`p`$. Set $`n_p=0`$ otherwise. We have

```math
\liminf_T \frac1{P_T}\sum_{p\le T}\frac{n_p}{m_0}\ge\delta,
  \qquad
  \frac{n_p}{m_0}\le \frac{\delta}{2}D_p+D_p F^{(p)}.
```

The first assertion uses a liminf for finitely many points. For the second one, if $`n_p\ge\delta m_0/2`$ then the same $`R`$ proves the event in $`F^{(p)}`$.

Apply Fatou to the average of $`D_p F^{(p)}`$ under $`\mathbb E_I`$, then (5), then the upper bound under $`\mathbb E_J`$, using $`L^2`$ convergence there. This gives

```math
\frac{\delta}{2}\Pr_I(A_{\epsilon,L})
  \le \liminf_T \frac1{P_T}\sum_{p\le T} \mathbb E_I D_p F^{(p)}
  \le \Pr_J(A_{\delta\epsilon/2,L}). \tag{7}
```

Take $`J`$ with $`2\rho\sup J<\delta\epsilon/2`$. The right-hand side of (7) tends to zero as $`L\to\infty`$, since the total count in the time window of (6) divided by $`R`$ tends to $`2\rho t`$ under $`\Pr_J`$. This last statement is inherited from almost sure density in the original process by weighting with the finite pair count. Thus (6) holds for only finitely many integer $`R`$ almost surely under $`\Pr_I`$. Use countably many positive rational $`\epsilon,\delta`$, gap intervals $`I`$ exhausting $`(0,\infty)`$ and translates of the starting window. This gives zero upper density for every pair simultaneously, by monotonicity of the count between consecutive integer multiples of its positive gap. Swapping $`i,j`$ does not affect $`\sigma`$. This proves (2).

## 4. Checks and limits

Run the finite checks with assertions enabled in Python 3.10 or later.

~~~sh
python3 -IB check.py
~~~

The checks exercise the class change on finite residue projections and the witness inequality of §3. They do not establish asymptotic estimates. The theorem rules out rational rank one without a measurable choice of a generator. A finite higher rational rank has not been excluded.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
