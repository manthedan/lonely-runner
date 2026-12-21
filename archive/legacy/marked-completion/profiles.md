# Typical sparse valuations

[Main results and proof index](README.md)

## 1. Rectangles of nonzero discrepancy

Fix $`x,u`$ as in [the incidence](incidence.md), and suppose the asserted vanishing of the form fails. Use one fixed multiplier on each side, fixed $`y,z`$ tests and the fixed finite factor $`1_{m\widehat{\mathbb Z}}(l)`$. Write $`K`$ for the bounded group kernel obtained there. Multiply one test by a scalar of modulus one as needed. There are positive-measure parts on each side such that

1. every row has positive real part at least $`\delta`$ on over $`80\%`$ of the other part and conversely,
2. every row and every column has average real part at least $`\delta'`$,

up to null sets, for some $`\delta,\delta'>0`$. Indeed start with a set where $`\operatorname{Re}K\ge\delta>0`$. Approximating by finite rectangle unions gives a rectangle with arbitrarily high relative density of that set. Discard rows and columns with more than a sufficiently small fixed fraction of exceptions. By taking the initial density close enough to one we retain both properties, using boundedness for the second. Continue to denote the restrictions of the group measure by $`\mu`$, writing $`\mu'`$ on the other side when helpful.

For $`p\in\mathcal P`$ beyond all fixed multipliers and divisors of $`m`$ put

```math
\beta_p(\lambda)=\nu_p(\beta)
```

with $`\nu_p(0)=\infty`$ in the local ring. For $`1\le h\le a_p`$ let $`E_{p,h}`$ be the projection obtained by averaging shifts in (3) over $`p^{-h}\mathbb Z_p`$, with normalized measure and zero shifts at the other primes. This preserves the finite base cutoff, since $`v\in p^{a_p}\mathbb Z_p`$. On either sparse test the local $`a`$ factor is $`1_{\mathbb Z_p}(a_p^{\mathrm{loc}})`$, where $`a_p^{\mathrm{loc}}`$ denotes the coordinate of $`a`$. At $`\beta_p\ge h`$ the projection acts identically. At $`\beta_p<h`$ its squared norm on this factor is at most $`1/p`$. Indeed averaging expands the ball by a factor at least $`p`$ and reduces its height by the same factor.

Consequently on any pair of group sublists lying on opposite sides of this threshold the absolute discrepancy on our fixed tests is

```math
O\big((\mu_1\mu_2/p)^{1/2}\big), \tag{5}
```

where $`\mu_1,\mu_2`$ are their masses. This uses commutation with $`E_{p,h}`$ and Cauchy–Schwarz.

## 2. Exceptional probabilities

Uniformly in $`h`$, on the two parts of Section 1 the threshold bits $`1_{\{\beta_p\ge h\}}`$ approach a common constant zero or one in probability as $`p\to\infty`$. For a proof along arbitrary sequences take weak $`L^2`$ limits $`F,G`$ of the bits on the respective parts. On products the limits are $`F\otimes G`$ by first testing on simple tensors. By (5), also imposing any additional group sublists, we get

```math
F(1-G)K=(1-F)G K=0
```

almost everywhere on the product. Thus on the support where $`K\ne0`$ both values are zero or both one. Almost any two rows have such support on a common set of columns of positive measure, and every column has positive support up to null sets. This proves that $`F,G`$ are the same constant bit. For a limit bit this is also strong convergence, proving the assertion.

Let $`q,q'`$ be the exceptional probabilities, choosing the common majority bit. On the exceptional rows, compare the lower bound from Section 1 with (5) on the majority columns and boundedness on the exceptional columns. We obtain

```math
\delta' q\ll \sqrt{q/p}+q q',
```

with constants now allowed to depend on the two parts. Since $`q'=o(1)`$ this gives $`q=O(1/p)`$ and likewise $`q'=O(1/p)`$.

The majority bit at $`a_p`$ is zero for all sufficiently large $`p\in\mathcal P`$, by (1) and positive mass. The finite valuation thresholds are clopen in the profinite base and the divisibility bound passes to the limit. Thus there is an integer $`e_p`$, $`0\le e_p<a_p`$, with

```math
\mu\{\beta_p\ne e_p\}+\mu'\{\beta_p\ne e_p\}
  \ll 1/p. \tag{6}
```

Take the last threshold with majority one, counting zero as such a threshold.

## 3. Removing smaller valuations

The union over all sufficiently large $`p\in\mathcal P`$ of $`\{\beta_p<e_p\}`$ has arbitrarily small mass on both parts. To prove this first use a finite set of such primes above $`R`$. For each parameter write $`J`$ for the set of primes at which it has a smaller valuation. For $`e_p>0`$ measure the commuting projection $`E_{p,e_p}`$ at each prime, assigning the complementary outcome to $`J`$. Concretely take the product projections $`P_J`$ with this pattern. They commute with $`C`$ and are mutually orthogonal with sum the identity.

For either test $`f`$, even after any group restriction, we have

```math
\sum_J\|P_J f-1_{\{\mathrm{set}=J\}} f\|^2
  \ll\sum_{p>R}p^{-2}.
```

Indeed the group cuts commute with the projections. An incorrect outcome for a parameter can occur only at a smaller valuation and costs at most $`1/p`$ in squared norm at that prime. Sum over primes using (6), counting an incorrect pattern twice. Thus by Cauchy–Schwarz the discrepancy equals the sum over matching group sets up to $`o_R(1)`$ uniformly in the finite set.

Restrict the rows to nonempty sets $`J`$. The matching sum is $`o_R(1)`$ by (4), since the largest mass of any one nonempty set on the column side is $`O(1/R)`$ by (6). The row lower bound of Section 1 now makes the union negligible, and similarly on the other side. Increase the finite set. Discard these smaller valuations beyond a fixed sufficiently large cutoff while retaining nonzero discrepancy on the original tests. We retain (6) and do not need the row and column lower bounds again.

## 4. The remaining operator assertion

On the retained parts, at all sufficiently large $`p\in\mathcal P`$ we have $`\beta_p\ge e_p`$. For any two fixed group parts and multipliers with these properties we prove

```math
\langle C D_c f,D_c g\rangle=\langle C f,g\rangle
  \qquad (c>0), \tag{7}
```

for the common finite cutoff of Section 1 and arbitrary real $`L^2`$ tests in $`y,z`$. The right hand side of (4) for our original bounded tests shrinks by $`1/c`$. Thus (7) contradicts the retained nonzero discrepancy.

We pass separately on each sign of $`y,z`$ to $`\log|z|`$ and $`\log|y/z|`$, multiplying by $`\sqrt{|y z|}`$ for unitarity. Fourier transform the first logarithm with kernel $`e^{-i\tau\log|z|}`$ and the usual unitary normalization. Then $`D_c`$ has multiplier $`e^{i\tau\log c}`$. It suffices that the pairing vanish when the two real transforms have supports in separated compact intervals of $`\tau`$. Indeed, by density this is block diagonality on the spectral intervals, with common endpoints null, and bounded step approximation gives (7).

We may take each test in the real coordinates to be a tensor of a bounded compactly supported function of $`\log|y/z|`$ and an inverse Fourier transform of a smooth compactly supported function of $`\tau`$. We may require a tail $`O(\exp(-c_1\sqrt L))`$ in $`L^2`$ outside $`|\log|z||\le L`$, for some $`c_1>0`$. To see density with this requirement, convolve in frequency with approximate identities obtained from the probability law of a sum of independent uniforms on $`[-j^{-2},j^{-2}]`$, $`j\ge1`$, rescaled to arbitrarily small support. This law has a smooth density. Its transform decays as stated, since for a large argument $`t`$ the factors with $`j\le\sqrt{|t|/2}`$ each have absolute value at most $`1/2`$. Start with smooth frequency tests supported strictly inside the desired intervals.
