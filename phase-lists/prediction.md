# Testing a profile from the first point

[Theorem](README.md) · [Transport](exchange.md)

## 1. A finite set of tests

We work on the retained profiles of [the exchange](exchange.md#1-the-retained-profiles). Assume the singular part in the theorem has positive mass. We use an arbitrarily small error parameter $`\eta>0`$. Constants in bounds of the form $`\exp(C H)`$ may depend on this choice.

Take the polynomial tests for singularity in [the individual digit proof](../phase-digits/concentration.md#1-a-test-for-the-singular-part), in the target window $`|s'|\le 2R`$. Thus given the target data $`z'`$ there is a measurably chosen polynomial $`f_{z'}`$ on the target solenoid satisfying

```math
0\le f_{z'}\le1,\qquad
\int f_{z'}\,dm_{\mathrm{Haar}}\le\eta,\qquad
\int(1-f_{z'})\,d\sigma_{z'}\le\eta. \tag{10}
```

In a measurable rational basis we may use a finite menu of these polynomials, including zero. Moreover, we may choose the menu entry using just the following data.

* The target component $`\omega'`$ may be used exactly.
* Use the residues of $`j',a'`$ modulo a fixed positive integer $`m_0`$, the interval containing $`s'`$ in a finite partition of $`[-2R,2R]`$, and finite partitions of the two extra marks if present.

Indeed first truncate the countable selection and then approximate the finitely many selection events by the algebra of finite unions of measurable rectangles of this form, making a partition by taking the first applicable entry. We can therefore arrange that (10) still holds except on a set of target data of mass at most $`\eta`$, with its first two inequalities holding everywhere. Require all frequencies $`w'`$ in the menu to satisfy

```math
m w'\in\Gamma^*(X'),\qquad \|m w'\|_{*,X'}\le B
```

for a sufficiently large fixed factorial $`m`$ and constant $`B`$, using zero on failure. This costs at most another $`\eta`$ by finiteness of the menu and absolute continuity of the component marginal. Finally output zero if the component test of [Lemma 2](exchange.md#3-counting-repeated-frequencies) fails, with further loss at most $`\eta`$ for large $`T`$. Write $`n`$ for an upper bound on the number of frequencies per polynomial.

For each possible profile $`d`$ use a finite set of guesses, of size independent of $`T`$, for the following **source** data. Guess the residue of $`a`$ modulo $`m_0`$, the parts containing the two extra marks, and an approximation to $`s`$ from a sufficiently fine fixed mesh. Together with $`W=(\omega,j,\Phi)`$ and the integers $`d,q,b`$ of the exchange, these suffice to run all the tests just given, using (7) and (8). In fact $`d`$ is coprime to $`m_0`$ for large $`T`$, and the shift $`j_0`$ is known. For the real displacement use the approximation multiplied by $`q/d`$, clipped to the target window. At the actual guess the target interval decision can differ only within twice the mesh width of a partition boundary. The loss for this is at most $`\eta`$ with the mesh sufficiently fine, by the target marginal bound and absolute continuity in the real gap. Use the actual source guess simultaneously for every substitution.

## 2. Success and cost of a test

Fix the source component, first label $`j`$, profile candidate $`d\in\mathcal D_i`$ and a guess. Write $`F_d(\Phi)`$ for the average, over $`q\in\mathcal D_i`$ and then $`b\bmod q`$, of the chosen target polynomial evaluated at the image (8) of $`\Phi`$. Say that the observation $`W`$ accepts $`d`$ if for at least one guess

```math
F_d(\Phi)\ge 1/2.
```

These are measurable tests using only $`W`$. In particular $`I`$ and all the profiles to be tested are known from $`\omega`$.

When $`d`$ is the actual profile and we use the actual guess, the integral of $`1-F_d(\Phi)`$ on the retained singular part is $`O_R(\eta)`$ for large $`T`$, allowing dependence on the fixed process and conditioning. Indeed integrate each summand in the exchange. The target singular part dominates the target marginal, so (10) bounds the integral except for the stated discards, all charged to that window. Thus the actual profile fails acceptance on arbitrarily small singular mass by taking $`\eta`$ small.

Under Haar measure of $`\Phi`$, each summand has mean at most $`\eta`$. We claim

```math
\int |F_d-\textstyle\int F_d\,dm_{\mathrm{Haar}}|^2\,dm_{\mathrm{Haar}}
  \le n^2 e^{C H}/M_i. \tag{11}
```

First choose any one $`b`$ at each $`q`$. Pulling back a character of row $`w'`$ multiplies it by a scalar of modulus one and changes its row to $`(q/d)w'`$. Among the nonzero rows a repetition can involve at most $`e^{CH}`$ different $`q`$ by Lemma 2 applied after multiplication by $`m`$. There are at most $`n M_i`$ terms of absolute coefficient at most one in the sum. Orthogonality and Cauchy over the repetitions give (11) for the average over $`q`$, using at most $`n e^{CH}`$ terms at each row. Average over the choices of $`b`$ using convexity to get the stated form. All target cuts and guesses here are fixed independently of $`\Phi`$.

With $`\eta<1/4`$, (11), [(6)](exchange.md#1-the-retained-profiles) and a union bound over the fixed guesses give

```math
m_{\mathrm{Haar}}\{\Phi: W\text{ accepts }d\}
  \le e^{C' H}/d. \tag{12}
```

## 3. The number of accepted profiles

On ordinary components, counting only first points in the residual process, their intensity in the first unit of time in the ordinary cell is

```math
d\Pr(\omega)\ c_Z(\omega)\,dj\,dm_{\mathrm{Haar}}(\Phi),
```

where $`c_Z`$ is the residual rate and $`dj`$ is Haar probability on $`K`$. Indeed the [conditional first moment](../prime-locality/recurrent.md#2-the-extended-process-and-its-factor) is constant over space given the real Kronecker factor including the real component. This remains true in the ordered process with its ergodic phase lift by [naturality](../prime-peaks/prediction.md#1-the-factor). Within each lifted component the phase is Haar, since every nonzero character has nonzero real frequency, and the phase given at time zero belongs to this factor. Shifting the phase to the point time preserves the displayed measure.

Use (12) and

```math
\sum_{d}\frac1d\le\prod_{p\le T}(1+1/p)
  \le \exp(H+O(1)).
```

Thus except on first-point mass tending to zero there are at most $`\exp(C''H)`$ accepted profiles, with $`C''`$ sufficiently large. The law of $`W`$ under $`\mathbb P_s`$ is absolutely continuous with respect to this fixed first-point measure. Indeed the full pair law counts a locally finite list of second points at every such first point, and the singular restriction only decreases this measure before normalization. Hence the bound on the number of accepted profiles holds with probability tending to one also under $`\mathbb P_s`$.

For primes below $`H^2`$ append every possible profile whose product is at most $`e^H`$. This costs at most $`e^H`$ choices and loses mass $`o(1)`$ since for Haar $`a`$ the expected log of this product is $`O(\log H)`$. The omitted primes in $`I_*\setminus I`$ have already been accounted for. Output the combined list, using an empty list in case the bound on the number accepted was exceeded. This proves the list assertion.

## 4. Conditional information

Write $`I_T=-\log\mathbb P_s(A_T\mid W)`$. For any list of size $`e^{C H}`$, the probability of inclusion with $`I_T>(C+1)H`$ is at most $`e^{-H}`$, by conditioning on $`W`$. This proves the first part of (1). To obtain the entropy estimate let $`\rho_T`$ be the distribution of the profile at a Haar displacement, giving independent digits of probabilities $`1/p`$. Under the joint law,

```math
\Pr\{I_T>-\log\rho_T(A_T)+u\}\le e^{-u}\qquad(u>0)
```

by the same conditional sum over profiles. The variable $`-\log\rho_T(A_T)`$ is bounded by $`\sum_{p\in A_T}\log p+O(H)`$, whose second moment under $`\rho_T`$ is $`O((\log T)^2)`$ by the prime reciprocal estimate with one and two log weights. This still holds under $`\mathbb P_s`$ by pair domination. Thus $`I_T/\log T`$ is uniformly integrable, proving the second part of (1).

Finally $`|A_T|/H\to1`$ in probability under $`\mathbb P_s`$ by pair domination and independence at Haar displacement. By the chain rule, $`I_T`$ is the sum over the given ordering of the negative logarithms of the probabilities of the actual digits given $`W`$ and the earlier digits. The individual terms are nonnegative. On $`I_T\le C H`$ and $`|A_T|\ge H/2`$, the proportion of agreeing primes where this term exceeds $`L`$ is at most $`2C/L`$. Choose $`C`$ and then $`L`$ sufficiently large and use $`c=e^{-L}`$. This proves (2).
