# Predicting a prime digit from a sparse disclosure

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At a singular phase event in a pair of observed points, the [single-digit list bound](../phase-rigidity/README.md#2-results) gives a short list at a typical prime of agreement. Here we predict one value with vanishing error after disclosing an arbitrarily small fixed proportion of the other digits. The proof gives a common bound on the information in the digit sums of any fixed number of independent phase samples.

## 1. Sampling

Use the [setting for nearly constant characters](../phase-rigidity/README.md#1-setting). In a stationary all-prime process with product factorial pairs, work on the ordered full extension at fixed positive rate thresholds and fixed ranks. Take a finite list of marked cosets of real recurrent classes whose phases are independent Haar in almost every real ergodic component. One coset is enough.

Count ordered pairs of distinct points in the ordinary finite cell $`K=\widehat{\mathbb Z}`$ per unit time of the first point, with real gap $`|s|\le R`$ in a fixed bounded window. Require a residual first point, one with no recurring real gap. Additional preserved selections of the pair are allowed as in that setting. For one marked coset of rank $`r`$ let $`\Phi`$ be its phase at the first point. Retain as data $`z`$ the real ergodic component $`\omega`$, the first label $`j\in K`$, the displacement $`(s,a)\in\mathbb R\times K`$ and optionally the two extra marks and the phases at the first point of any of the other marked cosets.

Given $`z`$ the phase law is a [mixture](../phase-joint/tests.md#1-transport-with-additional-observations)

```math
\alpha_z m_{\mathrm{Haar}}+(1-\alpha_z)\rho_z,
```

where $`\rho_z`$ is singular when $`\alpha_z<1`$. Weight the data by $`1-\alpha_z`$ and normalize, assuming positive total. We use this probability in the results below. In any measurable basis of the [intrinsic lattice](../prime-layers/short.md#1-phase-and-lattice) $`\Gamma=\Gamma(\omega)`$ take representatives $`x=(x_\infty,x_f)\in[0,1)^r\times K^r`$. At a prime $`p`$ with $`a\in pK`$ use the [linear digit](../phase-digits/place.md#2-the-digit-at-a-pair)

```math
Y_p(x)=\gamma_p(x_{l_p})\in\mathbb F_{l_p}
```

of the finite representative at the prime $`l_p\in[p/2,2p]`$. The nonzero linear form and $`l_p`$ depend only on $`\omega,p,j\bmod p`$. Put $`H=\log\log T`$ and take

```math
A=A_T=\{H^2\le p\le T:p\text{ prime},\ a\in pK\}.
```

We have $`|A|/H\to1`$ in the sense of convergence in probability, and the digit rule succeeds simultaneously throughout $`A`$ with probability tending to one. We can give arbitrary constant digits on failures, and arbitrary conventions if $`A`$ is empty.

## 2. Results

For any fixed $`n\ge1`$ take $`n`$ independent phases $`x_i`$ of law $`\rho_z`$ given $`z`$. Put

```math
S_p=\sum_{i=1}^n Y_p(x_i)\in\mathbb F_{l_p},
  \qquad S_A=(S_p)_{p\in A}.
```

**Theorem 1.** With $`C_r=4+(4+4r)\log 2`$, for each fixed $`n`$,

```math
-\log \Pr(S_A\mid z)\le C_r H \tag{1}
```

with probability tending to one. The probability inside the logarithm is the mass at the realized value. In particular the same constant works for every $`n`$.

**Theorem 2.** Order $`A`$ in any measurable way from $`z,T`$, allowing also independent randomization. Take a uniform $`p\in A`$ independently of the phases and randomization given $`z`$. Condition throughout on the order and choice of prime. Then

```math
\max_y\Pr(S_p=y\mid z,(S_t)_{t\prec p})
  \longrightarrow 1 \tag{2}
```

in probability. This includes the digit of one phase by taking $`n=1`$.

**Corollary 3.** Reveal a uniform subset of $`\lfloor\theta |A|\rfloor`$ sums at primes other than $`p`$, independently of the phases, where $`0<\theta<1`$ is fixed. There is a guess using $`z,p`$, this subset and its sums which is correct with probability tending to one. We may also take $`\theta=\theta(T)`$ tending to zero sufficiently slowly.

A single random bit shared by every digit would also satisfy the conclusion of Theorem 2. Marginal determinism given only $`z`$ remains open.

## 3. Proof guide

* [Reading the whole quotient](quotient.md) uses the array of finite modules at all subproducts. Each simultaneous digit vector costs one coset of a subgroup of controlled index.
* [The uniform bound](information.md) replaces a product of agreeing primes by a comparable product. The return estimate for short rows makes the exponent in the list bound independent of every fixed test cutoff, including the number of summands.
* [Prediction](prediction.md) applies (1) to many independent copies of the sums. If many prime steps remained uncertain, convolution over those copies would force more information than (1) allows.

The simultaneous list and convolution argument is due to the collaborator who proposed the factorial estimate in [Short dual rows](../phase-returns/README.md#2-results).

## 4. Checks

Run the [finite tests](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

There are 900 combined cells of digit vectors and residues, 13,500 kernel tests and 121,500 real carry tests. The likelihood bound is checked on 27,136 words in 510 experiments, including 438 strict inequalities. The discrete convolution bound is checked against the lazy walk expression after Jensen in 684 cases, with 100 equalities. The disclosure test uses 158,323 permutation and target samples with 769 different outcomes. These tests do not verify the limiting estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
