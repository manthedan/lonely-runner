# No divisibility frequency in an almost cover

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integer speeds. Write

```math
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for all }v\in V)
```

for uniform time modulo one, where $`\|\cdot\|`$ denotes distance to the nearest integer. An almost cover has $`p_N(V)\to0`$. There is no bound on the speeds here.

## 1. The theorem

For each $`N`$ take a probability law on finitely many positive integers $`D`$, and put $`d(S)=\Pr(D\mid v\text{ for all }v\in S)`$ for a set of labels $`S`$. Take a fixed $`0<a<1`$. Assume the [divisibility frequency conditions](../divisibility-panels/README.md#1-the-theorem)

```math
\begin{aligned}
  \sup_{D\text{ in the support}}\ \sum_{p\mid D,\ p\text{ prime}}\frac1p&=o(1),\\
  \sum_{v\in V}|d(\{v\})-a|&=o(N),\\
  \sum_{v,w\in V}|d(\{v,w\})-a^2|&=o(N^2).
\end{aligned}
```

**Theorem 1.** Under these assumptions $`\liminf_{N\to\infty}p_N(V)>0`$.

This includes every reciprocal prime power left by the [earlier restriction](../divisibility-panels/README.md). We use no hypothesis that the hits admit a finite-field representation. There is no assertion that every almost cover dispersed across many grids must admit a divisibility frequency. The general [single-grid question](../mixed-subcover/README.md) remains open.

For $`R>0`$ count the hits $`|vt-n|\le R/N`$ with $`n\in\mathbb Z`$, electing the least speed at each rational center $`n/v`$. Call a triple of distinct elected hits a triangle when its labels satisfy

```math
d(\{v_1,v_2,v_3\})>(a^2+a^3)/2.
```

**Theorem 2.** Under the same conditions, for each fixed $`R>0`$ the probability of any triangle tends to zero.

Here is the deduction of both statements from the case in which

```math
\#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
  \qquad(J>0\text{ fixed}). \tag{A}
```

By [the pruning argument](../divisibility-panels/README.md#3-deducing-the-theorem), one can delete labels costing $`o(1)`$ in original winning mass and obtain (A). The frequency assumptions pass with $`N`$ unchanged. The probability of seeing a deleted original winner at a fixed radius is still $`o(1)`$ since its contribution to the first moment scales by $`R`$. Every surviving original winner is elected again. Thus the statement about triangles on the pruned list proves Theorem 2.

If Theorem 1 failed, pass to an almost-covering subsequence and make the same pruning. Almost coverage is preserved. By the [capped moment lower bound](../panel-lines/README.md#assumptions) any limiting law at radius one has expected number of ordered triangles at least $`8/17`$. This contradicts Theorem 2 on the pruned lists, since the triangle test is almost surely continuous there in the limiting law as recalled below.

## 2. An average over sampled sublists

We use a deterministic theorem on finite simple matroids with events $`A_x`$, one per point, on a common probability space. Write $`q=1/a`$ and require that

```math
\Pr\left(\bigcap_{x\in S}A_x\right)=q^{-r(S)}
```

for every subset $`S`$, with $`r(S)`$ its matroid rank. In such a matroid a triangle is an ordered triple of distinct collinear points. By [the rank and size bound](../divisibility-panels/rank.md#2-the-rank-and-its-moments) each pair has at most $`q-1`$ completions. Thus when $`q<2`$ there are no triangles. Assume $`q\ge2`$ in the sequel.

For a sequence of these families of size asymptotic to $`d n`$, $`d>0`$, take arbitrary subsets $`Z_p`$ of the points, for primes $`p`$ in a fixed family $`\mathcal P`$ depending on $`q`$ with divergent reciprocal sum. Assume the sizes divided by $`n`$ tend to $`d/p`$ and the pairwise intersection sizes divided by $`n`$ tend to $`d/(ps)`$ for $`p\ne s`$. Suppose the triangle counts divided by $`n^2`$ tend to $`b`$ on the full family and to $`b_p/p^2`$ on $`Z_p`$. The [strict deficit theorem](averages.md#1-a-deterministic-theorem) proves that for some $`\epsilon_q>0`$,

```math
\limsup_{Y\to\infty}[b_p]_Y\le (1-\epsilon_q)b,\qquad
[b_p]_Y=\frac{\sum_{p\in\mathcal P,\ p\le Y} b_p/p}
{\sum_{p\in\mathcal P,\ p\le Y}1/p}. \tag{B}
```

The family $`\mathcal P`$ is specified in that theorem.

The argument for (B) has four parts.

* [Adding intersections](stars.md) uses the event law to add points on almost all pairs of coplanar lines that fail to meet. We average indicators over large families of lines. The resulting variables are close to binary and the enlarged system satisfies the rank law up to vanishing errors.
* [Projective components](geometry.md) passes to a measure limit after repeated extensions. Triangles are confined to countably many components. Almost every fixed number of points from one component generates a projective space over a finite field by repeatedly adjoining lines.
* [Finite samples](sampling.md) uses three affine cosets in such a projective space to recover the relative sizes and triangle counts, even when the component has infinite measure.
* [Prime averages](averages.md) applies the [finite-field theorem](../panel-fourier/fourier.md#1-a-sampling-theorem) to those samples. Extra independent vectors account for differing sublist proportions between components.

## 3. Application to return times

Suppose (A) holds and Theorem 2 fails at some fixed radius. Take a subsequence with the probability of a triangle bounded below there. Pass to joint limits of the hit configurations at this radius, radius one and radii tending to infinity, recording $`d(S)`$ on all their subsets. By [the rank theorem](../divisibility-panels/rank.md#2-the-rank-and-its-moments), in each limiting configuration the numbers are exactly the probabilities of §2, so the strict threshold for triangles detects precisely the distinct collinear triples. Indeed a triple has probability either $`a^2`$ or $`a^3`$, hence the test is almost surely continuous on each cardinality stratum. This already gives a contradiction if $`q<2`$.

For $`q\ge2`$ write $`X_R`$ for the count and $`\Theta_R`$ for the number of ordered triangles in the limiting law. By that rank theorem and [the quadratic scaling theorem](../panel-lines/scaling.md),

```math
\mathbb E X_R=\mu R,\qquad\operatorname{Var}X_R=\mu R,\qquad
\mathbb E\Theta_R=\tau R^2
```

for fixed $`\mu,\tau`$ across the radii, with $`\tau>0`$ by our choice and hence $`\mu>0`$.

Apply [the numerator sampling argument, §§1–2](../panel-fourier/samples.md#1-zeros-of-the-numerator) to the primes $`\mathcal P`$. It uses (A), the rank law and quadratic scaling, and works for any chosen countable family of primes. On further joint limits and with additional randomness when needed, it gives subsets $`Z_p`$ of the hits containing all those with numerator divisible by $`p`$. In probability as $`R\to\infty`$ at fixed primes,

```math
|Z_p|/R\to\mu/p,\qquad |Z_p\cap Z_s|/R\to\mu/(ps)
  \quad(p\ne s).
```

Moreover, for some $`\delta_p\ge0`$ with $`[\delta_p]_Y\to0`$,

```math
\liminf_{R\to\infty}\frac{p^2}{R^2}
\mathbb E\Theta_R(Z_p)\ge\tau-6(q-1)\mu\delta_p.
```

Here $`\Theta_R(Z_p)`$ counts ordered triangles inside $`Z_p`$. The lower bound comes from dividing the lifted time by $`p`$ to compare with radius $`R/p`$. The enlargement of the samples corrects the bias from electing only the least label at a center and never decreases the triangle counts.

Take a further joint distributional limit as $`R\to\infty`$ of

```math
\Theta_R/R^2,\qquad p^2\Theta_R(Z_p)/R^2,
```

calling the limits $`b,b_p`$, and include the size coordinates divided by $`R`$. The latter converge in probability to the constants just given, with $`X_R/R\to\mu`$ even in $`L^2`$. The limits exist along a subsequence by the pair completion bound, tightness and countability. The same bound gives uniform integrability at each fixed prime since $`(X_R/R)^2`$ is uniformly integrable. Thus $`\mathbb E b=\tau`$ and $`\mathbb E b_p\ge\tau-6(q-1)\mu\delta_p`$.

Almost surely these limits satisfy (B). Indeed any point of the support of the joint limiting law with the required size coordinates is realized by a deterministic sequence of the finite event matroids and subsets from the limiting fixed-radius experiments. Choose successively smaller open neighborhoods involving finitely many coordinates. Each has positive probability at sufficiently late indices by weak convergence. This gives the deterministic sequence, and the support has full measure by the countable base. The same argument gives $`0\le b_p\le(q-1)\mu^2`$ simultaneously for all $`p`$. Taking upper Fatou in (B) now yields

```math
\tau\le\limsup_{Y\to\infty}[\mathbb E b_p]_Y
  \le (1-\epsilon_q)\tau,
```

the desired contradiction. This proves Theorem 2 and hence Theorem 1.

## 4. Varying divisibility probabilities

Theorem 2 also removes the prime-power qualification in [the third moment argument for divisor profiles](../divisor-profiles/absence.md#4-third-moments). Indeed take any interior atom in that argument and the corresponding slowly shrinking frequency band. Theorem 2 applies to the labels in the band since the single and pair conditions hold with its limiting frequency. Any original winner there is still elected when restricting to the band. Thus no triangle occurs at the atom in the limiting law, with either endpoint marginal. As in the cited argument, the countably many atoms suffice by the pair intensity formula. This use requires no change of the original winning masks in the profile theorem.

## 5. Checks

Run [check.py](check.py) and [check_sampling.py](check_sampling.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
python3 -IB check_sampling.py
~~~

The tests verify line residual identities, formation of new points, additive counts with extra coordinates and the coset resampling identities on finite examples. The proofs of the asymptotic assertions are in the four chapters above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
