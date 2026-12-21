# A harmonic comparison with a cutoff on the common divisor

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We compare a restricted harmonic sum with its real integral. Two lists must avoid short grids starting at zero. The third may have arbitrary concentration on such grids. A further exclusion concerns only progressions of rank two shared by all three lists. There is no additive energy hypothesis in the comparison.

## 1. The result

Write $`\lesssim`$ and $`\asymp_*`$ for comparisons allowing factors $`N^{o(1)}`$ uniform over the data at each instance. Fix $`0<\alpha_0<\alpha`$ where $`\alpha>4/11`$ is the exponent of [Active Lifts](../active-lifts/README.md#1-results), with $`\alpha<.37`$. Take fixed $`C>3`$, $`\kappa>0`$, and

```math
N^{1/C}\le H\le N^{\alpha_0},\qquad h_i\asymp_*U_i\asymp_* H
  \quad(1\le i\le3).
```

Take sets $`V_i`$ of at most $`N`$ positive integers in $`[N h_i/2,N h_i]`$. Assume

* For each $`i=1,2`$, no grid $`a[1,N H^\kappa]`$ for a positive integer $`a`$ contains at least $`N H^{-\kappa}`$ labels of $`V_i`$. Here all indices are integers.
* No progression

```math
P(a,b;I,J)=\{a x+b y:x,y\in\mathbb Z,\ |x|\le I,\ |y|\le J\},
  \qquad (2I+1)(2J+1)\le N H^\kappa \tag{1}
```

contains at least $`N H^{-\kappa}`$ labels of every $`V_i`$. Take integer steps and nonnegative integer lengths, without any properness requirement.

Take weights on label triples of the form

```math
c(v)=\mathbb E_\omega\prod_{i=1}^3 c_i(v_i;\omega),
  \qquad |c_i(v_i;\omega)|\lesssim1,
  \quad v=(v_1,v_2,v_3)\in V_1\times V_2\times V_3.
```

These can be complex. Require $`(v_1,v_2)\lesssim1`$ on the support of $`c`$, where parentheses on integers denote gcd. For example, one can impose a particular subpower gcd by an average of signs as in [Box Outside §3](../box-outside/transfer.md#3-divisibility-data). For each role take a smooth test $`\psi_i`$ of common compact support away from zero, with each fixed derivative bounded by a subpower. Use

```math
e(x)=\exp(2\pi i x),\qquad
\widehat\psi(s)=\int_{\mathbb R}\psi(x)e(-x s)\,dx.
```

**Theorem 1.** Take positive integers $`B_i\lesssim1`$ and $`T\asymp_* H^{1/10}`$. Write $`\mathcal I`$ for

```math
\frac{N}{H}\frac1{N^3}\sum_v c(v)
\sum_{\substack{m\in\mathbb Z^3,\ v\cdot m=0\\
(B_1m_1,B_2m_2,B_3m_3)\le T}}
\prod_{i=1}^3\psi_i(m_i/U_i).
```

There exists a fixed $`\delta>0`$ such that

```math
\mathcal I=
  \frac{U_1 U_2 U_3}{H^3}\frac1{N^3}
\sum_v c(v)(v_1,v_2,v_3)
\int_{\mathbb R}\prod_{i=1}^3
\widehat\psi_i\left(-\frac{U_i v_i}{N H^2}s\right)ds
  +O(H^{-\delta}). \tag{2}
```

The saving can be uniform when the fixed parameters and support stay fixed and the subpower bounds are common. All arguments by contradiction can take limits of exponents after passing to subsequences. In particular, if a bound by a fixed power saving fails, we can choose increasingly large instances retaining a lower bound up to subpowers. When tests vary it suffices to impose the subpower bounds through successively higher fixed derivative orders on this sequence.

## 2. Proof guide

[Expansion](expansion.md) uses the divisor sum for the cutoff and evaluates the terms with two or three common centers. [The remaining terms](residual.md) can be restricted to bounded levels with a small power of slack. Here a central term paired with two residual terms requires the geometry of [Axial Counts](../axial-counts/README.md).

There are then two estimates.

* When the third list also avoids short grids, [individual cutoffs](cutoffs.md) on fixed sublists yield [a cancellation across divisors](recombine.md). The sublists and cutoffs have to be chosen before the divisor expansion. This gives the error bound for the full sum over divisors.
* When the third list lies in a short grid, [projection](projection.md) takes care of any term with a dispersed list of residues. For the remaining terms, [the branch average](branches.md) uses distinct characters on the fiber of the grid. This gives the error bound separately at every divisor.

[The final decomposition](finish.md) combines the estimates for an arbitrary third list. In particular the common progression exclusion applies only to the three lists together throughout. The proof does not address arbitrary label heights or the general single-grid question.

## 3. Finite checks

Use Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [checker](check.py) exercises 81,000 cutoff identities, 7,820 residue sums, 648 common-denominator changes of basis, 1,500 projections and 5,760 choices of characters on a grid fiber. It also checks the averaging identity on cyclic refinements. The power estimates use the asymptotic arguments given above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
