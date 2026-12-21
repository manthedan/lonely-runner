# An additive energy obstruction above linear height

AI-assisted research preprint for independent review, 17 December 2026. [Repository index](../../../README.md)

A list that covers almost all times at the Lonely Runner radius must have many additive coincidences if the largest speed grows sufficiently slowly. The gain over the direct sumset bound can be almost a full power of the height ratio. The argument does not prove the Lonely Runner Conjecture.

## Full result

**[Theorem across all speed scales](range.md).** Fix $`\kappa>0`$. There exist $`c>0`$ and $`H_0`$ such that whenever $`H_0\le H\le N^c`$ and $`V\subset [1,NH]`$ is a set of at most $`N`$ distinct positive integers,

```math
p_N(V)<c\quad\Longrightarrow\quad
\#\{(a,b,c',d)\in V^4:a+b=c'+d\}>N^3 H^{-\kappa}.
```

Here $`p_N(V)`$ is the fraction of times at which **all** the runners stay farther than $`1/N`$ from the starting point. The estimate uses no lower cutoff on individual speeds. In particular if $`H\to\infty`$, $`\log H=o(\log N)`$ and $`p_N(V)\to0`$, then the ratio of additive energy to $`N^3`$ is $`H^{-o(1)}`$. It may still tend to zero.

The proof starts with comparable speeds to isolate the analytic estimates. The [last chapter](range.md) removes that restriction, including for the third moment below.

## Comparable speeds

**Theorem.** Fix $`C>1`$ and $`\kappa>0`$. There are constants $`c>0,H_0`$ such that for $`H_0\le H\le N^c`$ and a set $`V\subset [NH/C,NH]`$ of at most $`N`$ distinct positive integers, one has

```math
p_N(V)<c\quad\Longrightarrow\quad
E(V)>N^3 H^{-\kappa}. \tag{1}
```

Here $`p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V)`$ at uniform time $`t\in\mathbb R/\mathbb Z`$, with $`\|\cdot\|`$ denoting distance to the nearest integer. Here $`E(V)`$ counts ordered quadruples $`(a,b,c,d)\in V^4`$ with $`a+b=c+d`$. A common integer factor may of course be restored to all speeds.

For comparison, Cauchy on the sumset in this range gives order $`N^3/H`$ for a list of size comparable to $`N`$. The estimate (1) also applies when $`H\to\infty`$ arbitrarily slowly. It does not yield a constant fraction of $`N^3`$ for unbounded $`H`$, nor an unrestricted inverse theorem.

All statements concern integer speeds and a common starting point.

The proof uses the following moment calculation, which requires no coverage hypothesis.

**Moment statement.** Assume $`0<\kappa<1`$ and $`N=H^{\omega(1)}`$ as $`H\to\infty`$, meaning $`\log N/\log H\to\infty`$. Suppose

```math
|V|\le N,\quad V\subset [NH/C,NH],\qquad E(V)\le N^3 H^{-\kappa}.
```

One can discard $`o(N)`$ labels and obtain a list $`V'`$ whose expected number of ordered triples of hits at three different centers is

```math
\left(\frac{2|V'|}{N}\right)^3+o(1). \tag{2}
```

The calculation works for any further sublist. The triple at time $`t`$ has three integer numerators $`m_i`$ satisfying $`|v_i t-m_i|\le 1/N`$, and the centers $`m_i/v_i`$ have to be different. No merging is done in (2).

We prove this using a Fourier transform on **integer determinants of pairs of hits**. Their typical sizes are of order $`H`$. The proof handles both the minor arcs, by an incidence bound, and neighborhoods of small-denominator rationals, by estimates on a product of a unit group and a real interval. The main term is computed directly.

## Proof guide

1. [Minor arcs](minor.md) gives a mixed incidence estimate using paths between sampled frequencies. [Projection](projection.md) controls the total cost of splitting the Fourier sums by multiplicative conductor on the major arcs.
2. [Short products along paths](paths.md) gives a second path argument. We remove frequent divisors at **both** ends of an edge. The remaining products have small gcd along enough paths to exploit the spacing of slopes. [A congruence with a real coordinate](hybrid.md) uses the estimate in a smooth kernel. [Two-sided estimates](operators.md) include a positive trigonometric majorant with factored multipliers.
3. [Rational arcs](rational.md) finds one physical point witnessing many large Fourier values. Applying the path estimate both to the angular samples and to the physical density leaves just the equality case treated by the positive majorant. [Combining scales](scales.md) gives the integrated product estimate at different multiplier lengths.
4. Sections 1–5 below give the triple identity, the main term and the deduction of (1). The only dependency on other results in this repository is the triple lower bound used **after** (2).
5. [Removing the comparability hypothesis](range.md) controls the three different physical normalizations. In particular, the range of the determinant multiplying the largest speed depends only on the other two speeds.

Write $`\lesssim`$ for losses $`H^{o(1)}`$ throughout, and $`e(t)=\exp(2\pi i t)`$. Constants can depend on fixed parameters. All uniform power gains below are understood along the indicated sequences. If a gain failed one could take a sequence with loss in the exponent tending to zero and then take subsequences of the bounded logarithmic parameters. Divisor losses for integers of polynomial size are subpower by the elementary divisor bound.

## 1. A harmless deletion

For all fixed exponents $`B`$ that will be used, we may assume that each retained speed has at most $`H^{o(1)}`$ divisors through $`H^B`$, and $`o(\log H)`$ distinct prime factors through $`H^B`$. To see this, let $`M=NH`$. For each fixed integer $`\ell\ge1`$, the mean over $`v\le M`$ of the $`\ell`$-th power of the number of divisors $`\le H^B`$ is at most

```math
\sum_{d_1,\dots,d_\ell\le H^B}\frac1{\operatorname{lcm}(d_1,\dots,d_\ell)}
  \le\prod_{p\le H^B}\left(1+\sum_{a\ge1}\frac{(a+1)^\ell}{p^a}\right)
  \le(\log H)^{O_{\ell,B}(1)}.
```

For the prime count $`\omega_0`$ in question, $`\mathbb E z^{\omega_0}\le\prod_{p\le H^B}(1+(z-1)/p)`$ for fixed $`z>1`$, by expanding the product and counting multiples. Markov, choosing $`\ell`$ or $`z`$ sufficiently large for each fixed tolerance and then using a diagonal selection, gives both assertions outside $`o(M/H)=o(N)`$ integers. One may likewise diagonalize over all fixed $`B`$. These properties persist upon division by any divisor. Write $`V'`$ for what remains.

It follows in particular that for each fixed $`L`$ the number of ordered pairs in $`V'`$ with $`\max(v,w)/(v,w)\le LN`$ is $`o(N^2)`$. Indeed such a gcd is at least $`H/(CL)`$. For a fixed $`v`$ there are $`H^{o(1)}`$ possible gcds up to $`H^3`$, each with $`O_{L,C}(N H^{-\kappa/4})`$ partners by (2) in [Rational arcs](rational.md), with $`\mu_k`$ computed for $`V'`$. The tail for gcds above $`H^3`$ admits an estimate independent of the size of $`N`$. For fixed $`v`$ use the bound $`NH/d`$ for partners at each divisor $`d`$ of $`v`$. The expected value of $`\sum_{d\mid v,d>H^3} H/d`$ over integers through $`NH`$ is at most $`H\sum_{d>H^3}d^{-2}=O(H^{-2})`$. Thus this tail costs $`o(N^2)`$ even on summing over all $`v\le NH`$. This proves the required pair bound.

## 2. An exact triple identity

For an ordered speed triple write $`\mathbf v=g\mathbf w`$ where $`g`$ is its gcd. Put $`h_0=H/g`$, $`\mathbf x=\mathbf v/(NH)=\mathbf w/(Nh_0)`$. The notation $`h_0`$ here is a scale, while $`H`$ denotes the original height ratio. Define a continuous nonnegative function on $`\mathbf a\in\mathbb R^3`$ by

```math
K_{\mathbf x}(\mathbf a)=
  \int_{\mathbb R}
{\mathbf{1}}_{[-1,1]^3}\left(\frac{\mathbf x\times\mathbf a}{|\mathbf x|^2}
  +s\mathbf x\right)\,ds.
```

It is continuous jointly for $`\mathbf x\in[1/C,1]^3`$, since it is the length of an intersection of intervals with continuous endpoints. We may multiply it by a fixed compact cutoff equal to one on a neighborhood of all $`\mathbf a=\mathbf x\times y`$ for $`|y|_\infty\le1`$, since we test it only on $`\mathbf x^\perp`$. The probability of three hits at different centers is exactly

```math
\frac1{N^2 h_0}
\sum_{\substack{\mathbf A\in\mathbb Z^3,\ \mathbf A\cdot\mathbf w=0\\
A_1 A_2 A_3\ne0}}
K_{\mathbf x}(\mathbf A/h_0). \tag{3}
```

In fact $`\mathbf A=\mathbf w\times\mathbf m`$ runs over the integral orthogonal lattice. For surjectivity choose integral $`\mathbf u`$ with $`\mathbf u\cdot\mathbf w=1`$ and take $`\mathbf m=\mathbf A\times\mathbf u`$. The kernel on integral columns is exactly $`\mathbb Z\mathbf w`$. The three nonzero coordinates express distinctness of centers. For one class of numerators modulo $`\mathbf v`$, the error vector $`N(t\mathbf v-\mathbf m)`$ traces the line in the definition of $`K`$ at parameter rate $`N^2 H`$, because $`\mathbf x\times N(t\mathbf v-\mathbf m)=-\mathbf A/h_0`$. There are $`g`$ classes modulo $`\mathbf v`$ for each $`\mathbf A`$. Integrate over the whole real line for one representative of each class to account for all its integer translates. There is no double counting since the numerator vector at a given time is unique for large $`N`$. This proves (3), even for repeated speeds, which have zero left side.

For later use, the continuum integral is

```math
\frac1{|\mathbf x|}\int_{\mathbf x^\perp} K_{\mathbf x}(\mathbf a)\,
d{\mathcal H}^2(\mathbf a)=8. \tag{4}
```

Indeed on the plane $`\mathbf a\mapsto(\mathbf x\times\mathbf a)/|\mathbf x|^2`$ has area Jacobian $`|\mathbf x|^{-2}`$, and the line coordinate contributes $`|\mathbf x|`$.

Large gcds have negligible cost in (3). Necessarily $`g\le C_1 H`$ with an absolute constant $`C_1`$ by the support in the plane. For $`W_g=\{v/g:v\in V',\ g\mid v\}`$ set $`n_g=|W_g|`$, $`E_g=E(W_g)`$. For fixed $`\mathbf A`$ with all entries nonzero the relation on $`W_g^3`$ has at most $`\sqrt{n_g E_g}`$ solutions. This follows from Cauchy first on the target and then on the difference counts for the two dilated input sets. Moreover $`\sum_{g\le C_1 H} n_g\lesssim N`$ and $`\sum_{g\le C_1 H} E_g\lesssim E(V')`$ by divisor sparsity. Since there are $`O(h_0^3)`$ admissible coefficient vectors, the contribution for $`g>H^{1-\kappa/8}`$ is at most

```math
O(H^{\kappa/4})\,N^{-2}\sum_g\sqrt{n_g E_g}
  \lesssim H^{-\kappa/4}.
```

The proportion of speed triples with such gcd tends to zero as well. For $`g\le C_1H`$ this follows from divisor sparsity and $`n_g\ll N H^{-7\kappa/32}`$ on that range by (2) of [Rational arcs](rational.md). For $`g>C_1 H`$ one can use the same mean-divisor tail bound as in Section 1 above $`H^3`$, with the intermediate range up to $`H^3`$ handled by divisor sparsity and the same energy bound.

## 3. Separation and the main term

Fix $`g\le H^{1-\kappa/8}`$. Thus $`h_0\ge H^{\kappa/8}`$, and all subpower losses and divisor hypotheses hold with $`h_0`$ in place of $`H`$. The same is true of the energy bound. For speed triples in $`W_g^3`$ we want to require gcd one. It suffices to impose this only at primes up to $`H^{B_1}`$, where $`B_1`$ is a sufficiently large fixed exponent, bigger than $`A`$ of [Minor arcs](minor.md) and at least $`10`$. Indeed for the original triples the product of their gcd prime powers at primes through this cutoff is uniquely defined. Among divisors $`g\le H^{1-\kappa/8}`$ at most one can leave a quotient triple free of common primes in this range. If the quotient has a common prime beyond the cutoff, distinct-center hits are impossible by the upper bound on $`g`$ in Section 2. The extra terms due to this relaxation cost $`o(1)`$ in both expressions, including the discrete one. Indeed for each fixed $`g`$ and each nonzero coefficient triple, the number of solutions with a common prime $`p>H^{B_1}`$ in the quotients is at most $`(NH/p)^2`$ by fixing two labels. Summing over $`p`$, the $`O(h_0^3)`$ coefficients and the $`O(H)`$ choices of $`g`$ in (3) costs $`O(H^{5-B_1})`$. In the continuum expression use the tail estimate of Section 1.

Here is a nonnegative separation of this condition. For every prime in range independently choose the three bits

```math
(0,0,0),\ (0,1,1),\ (1,0,1),\ (1,1,0)
```

with equal probabilities. For each role $`i`$ put a weight on $`w\in W_g`$ equal to the product of twice its bit over the primes in range dividing $`w`$. Each weight is bounded by $`H^{o(1)}`$. The expected product of the three weights is exactly the gcd test, by pairwise independence and the absence of a triple of ones. For every fixed outcome the three supports share no prime through the cutoff, precisely the condition needed in [Combining scales](scales.md).

We apply the Fourier bounds first to a tensor test

```math
\prod_{i=1}^3 f_i(w_i)\psi_i(A_i/h_0),
```

where each $`f_i`$ includes the bit weight and a bounded factor depending on $`x_i`$, and each $`\psi_i`$ is smooth of fixed compact support, allowed to meet zero. Retain the restriction $`A_i\ne0`$. By ordinary Fourier orthogonality the sum in (3) over all ordered triples in $`W_g^3`$ for this test, using the separated weights, equals

```math
Y h_0\int_{\mathbb T} B_1(\theta)B_2(\theta)B_3(\theta)\,d\theta,
  \qquad Y=N h_0,\quad
B_i(\theta)=\frac1{Nh_0}\sum_{w_i} f_i(w_i)
\sum_{A_i\ne0}\psi_i(A_i/h_0)e(A_i w_i\theta). \tag{5}
```

The prefactor uses $`(Nh_0)^3/(N^2 h_0)=Y h_0`$.

Split each test on the positive and negative half-lines by a smooth dyadic partition at scales $`1/Q_i`$ down through a final scale $`Q_i\asymp h_0`$. These are the sums of [Combining scales](scales.md), with uniformly bounded smooth tests in the rescaled variable. Use that chapter with $`H`$ there equal to $`h_0`$ here. The error outside the principal interval in each product, multiplied by $`Yh_0`$, is bounded by a fixed negative power of $`h_0`$ times $`\mu=n_g/N`$ for the sublists in §4, taking the common exponent $`\eta=\kappa/1000`$. The same is true of the following replacements on that interval. Put $`\theta=u/(Y h_0)`$. Replace the coefficient sums divided by $`h_0`$ by the corresponding integrals

```math
\int \psi_{i,Q_i}(a)e(u x_i a)\,da,
```

where $`\psi_{i,Q_i}`$ is the piece at that scale before rescaling. Indeed, if some $`Q_i\ge h_0^{1/2}`$ both the discrete and continuous products integrated on $`|u|\le h_0^\eta\min Q_i`$ cost at most $`H^{o(1)} h_0^\eta\min Q_i/\prod Q_i`$, which is a negative power. Otherwise Poisson summation for the rescaled tests gives an arbitrarily large power saving since the mesh is $`Q_i/h_0`$ and $`|u|/Q_i\le h_0^\eta`$. The continuous integral can be extended to all real $`u`$ by rapid decay from the factor of smallest $`Q_i`$.

Summing the dyadic pieces in the continuous expression and using Fourier inversion in $`\mathbf x\cdot\mathbf a`$ gives

```math
\frac{1}{N^3}\sum_{w_1,w_2,w_3}
  \frac{\prod f_i(w_i)}{|\mathbf x|}
\int_{\mathbf x^\perp} \prod\psi_i(a_i)\,d{\mathcal H}^2(\mathbf a)
  +O(\mu h_0^{-\gamma'}). \tag{6}
```

The continuum portions below the last scale, if omitted, cost $`O(\mu^3 H^{o(1)}/h_0)`$ by integrating on the plane with any two coordinates free. There are only logarithmically many scales. The exponent $`\gamma'>0`$ is uniform over $`g`$ and the bit assignments.

## 4. Uniformity over divisors

For $`g\le H^{1-\kappa/8}`$ with $`n_g\ge NH^{-5}`$ we have

```math
\mu=n_g/N\ge h_0^{-40/\kappa},\qquad
E(W_g)\le N^3 h_0^{-\kappa}.
```

Use $`B_*=40/\kappa`$ in the analytic chapters. In the major and minor arcs the power saving is relative to $`\mu`$ throughout. The quadrature and tail bounds in §3 carry a factor $`\mu^3`$ directly from summing the weights. The large-scale cost there is $`\lesssim\mu^3 h_0^{-1/2+\eta}`$. If uniformity failed, a worst sequence of divisors and allowed weights would still have $`N=h_0^{\omega(1)}`$ with subpower losses in $`h_0`$, contradicting the estimates. This justifies (6) with some fixed $`\gamma'>0`$ for all such divisors and all assignments of the bits. Thus

```math
\sum_g\mu h_0^{-\gamma'}\lesssim H^{-\kappa\gamma'/8}
```

on the indicated range.

## 5. Conclusion

For $`g`$ with $`n_g<N H^{-5}`$, the trivial relation count $`n_g^2`$ per nonzero coefficient triple in (3) gives a total

```math
O\left(H^2\,N^{-2}\sum_{g:n_g<NH^{-5}} n_g^2\right)=o(1)
```

in the relevant range. The continuum contribution there is negligible too. For other $`g`$, take $`\mu=n_g/N`$ and use Section 4 with the fixed lower cutoff in the variable $`h_0`$. Since $`\sum_g\mu\lesssim1`$, summing all errors over this range still gives $`o(1)`$. In particular (6) is valid in aggregate after averaging over the bits.

On the compact windows for $`\mathbf x,\mathbf a`$, uniformly approximate $`K_{\mathbf x}(\mathbf a)`$ from above and below by finite sums of the tensor tests used in (5), without the bit weights, which are applied separately. This follows by ordinary uniform approximation and a smooth product cutoff equal to one on a slightly enlarged support, adding and subtracting the uniform error times this cutoff. The two tests can be arranged to differ by at most any prescribed positive constant and have a common fixed compact support. Formula (6) for their difference costs $`O_C(1)`$ times that constant after summing, because after the expectation over bits each original speed triple is used at most once. Take the approximation error to zero last. The contribution for each triple in the continuum expression is then $`8/N^3`$ by (4). The omitted speed triples have cardinality $`o(N^3)`$, as proved in Section 2 and the small-list bound above. This proves (2).

If (1) failed for a fixed $`C,\kappa`$, we could take $`H\to\infty`$, $`N\ge H^j`$ along $`j\to\infty`$, $`p_N(V)\to0`$ and $`E(V)\le N^3 H^{-\kappa}`$. We may decrease $`\kappa`$ to be less than one. Deleting $`o(N)`$ speeds keeps $`p_N\to0`$ by the union bound. The pair condition from Section 1 then permits the [two-displacement raw triple estimate, (5)](../short-relations/moments.md#4-two-displacements). It gives the strict lower bound $`(2|V'|/N)^3+1/80-o(1)`$ for the left side of (2), a contradiction.

### Pair estimate needed at the last step

One may use the cited triple bound directly. In this comparable range its pair input also admits a shorter verification. Discard additionally the $`o(N)`$ labels with $`\sum_{p>H^3,\ p\mid v}1/p>H^{-1}`$, since the sum of these quantities over all $`v\le NH`$ is $`O(NH^{-2})`$ by counting multiples. The upper moment holds on every further sublist. For the remaining pairs with $`g=(v,w)\le H^{1-\kappa/8}`$ the reduced ratio $`R=\max(v,w)/(Ng)`$ is at least $`H^{\kappa/8}/C`$ and at most $`H`$. Put $`j=\lfloor\log_2 R\rfloor`$, $`y=j^2`$. The deletion in §1 gives $`\sum_{y<p\le H^3,\ p\mid vw}1/p=o(1/\log H)`$. Together these two deletions remove the large-prime exception in [the marked pair estimate, §3](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). Only its elementary prefix calculation is needed.

For each of the two prescribed turnovers in [the lower bound](../short-relations/moments.md#4-two-displacements), a deterministic displacement at most the longest interval suffices. If $`b_v`$ counts retained centers at $`v`$ and $`\ell_v=2/(Nv)`$, solve $`\sum_v b_v\min(\Delta,\ell_v)=s`$ at $`s=1/5,2/5`$. The continuous left side ranges from zero to the retained mass, which is at least $`1-o(1)`$. At each center split the original and displaced intervals into the intersection and two differences, which are disjoint. Thus all mixed second moments of different roles and all second falling factorial moments use different centers. A pair overlap as a function of signed displacement has integral equal to the product of its piece lengths. Retention depends only on the gcd of numerator and speed because the shared-center test is divisibility by the reduced denominator.

The interval lengths differ by a factor of at most $`C`$. Therefore each signed overlap kernel is supported in a fixed multiple of the longer length, with variation and maximum bounded by a constant times the shorter length. Apply the prefix calculation on each sign to obtain the products of the means. It applies also to complementary masks in the discarded-retained count. The negligible pairs excluded by the gcd condition cost $`o(1)`$ since each nonzero-displacement contribution is $`O_C(1/N^2)`$ by counting grid differences in this support.

## Finite checks

Run from this directory with Python 3.10 or later.

```sh
python3 -IB check.py
python3 -IB check_paths.py
python3 -IB check_range.py
```

[The first script](check.py) compares exact triple integrals with (3) and checks the unit lift in the projection calculation numerically. [The second](check_paths.py) tests the divisor decomposition, telescoping, slope spacing and exponent inequalities. [The third](check_range.py) checks the exponent comparisons across the different scales. These are finite checks of ingredients. The limiting assertions require the arguments above.
