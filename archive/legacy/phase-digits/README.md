# Predicting phase digits at observed pairs

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At a pair in an all-prime process, the law of a recurrent lattice phase splits into a Haar part and a part singular in the finite coordinates. We show that the singular part can be detected using one linear digit at a time. For most primes $`p`$ where the two observed labels agree, a digit with about $`p`$ possible values is predictable to a list of order $`\log p`$. This applies even when neither observed point belongs to the recurrent class.

## 1. Theorem

Take the setting and conditional pair measures of [the phase decomposition theorem](../prime-layers/README.md#1-setting-and-result). In a stationary all-prime process with product factorial pairs choose a positive-rate coset of a real recurrent class by its index on the full extension. Use fixed positive thresholds on class and coset rates and fixed dimension $`r`$, exhausting those cases if desired. For an ordered pair, use

* the real ergodic component $`\omega`$,
* the first finite coordinate $`j\in K=\widehat{\mathbb Z}`$,
* the displacement $`(s,a)\in\mathbb R\times K`$ and optionally the two extra marks.

Call the data $`z`$. Use the pair measure $`\nu`$ per unit length of the first point's time, on $`|s|\le R`$ for any fixed $`R`$. As in that theorem one may count only pairs chosen by any measurable rule on the full process preserved by translations and positive rational dilations. The conditional phase law at the time of the first point is

```math
\nu_z=\alpha_z m_{\mathrm{Haar}}+\sigma_z,
```

where $`\sigma_z`$ is singular in the finite coordinates. Use [the integral lattice basis](../prime-layers/phase.md#2-finite-coordinates) to choose phase representatives $`x=(x_\infty,x_f)`$ with finite coordinates in the product of the local lattices $`K_\ell`$. Fix any measurable choice of basis and phase lift as there.

For an agreement prime $`p`$, meaning $`a\in pK`$, use [the rule (4)](place.md#2-the-digit-at-a-pair). It depends only on $`\omega,p,j\bmod p`$. On success it gives a prime $`l=l_p`$ in $`[p/2,2p]`$ and a surjective linear form on $`K_l/lK_l`$, giving a digit

```math
Y_p(x)=\gamma_p(x_l)\in\mathbb F_l.
```

The rule reads off an index-$`l`$ change of lattice when retaining the points with label $`j\bmod p`$. The prime $`l`$ need not be $`p`$.

**Theorem 1.** For a uniform choice among agreement primes $`p\le T`$ as $`T\to\infty`$, the rule succeeds with probability tending to one and $`l/p\to1`$ in probability. These and the following statements use the pair measure on the given window, with probabilities normalized if its mass is positive.

1. For each $`\epsilon>0`$ there exists $`D<\infty`$ such that a list of at most $`D\log p`$ values chosen from $`z,p`$ contains $`Y_p(x)`$ except on limiting mass at most $`\epsilon`$ under $`d\nu(z)\,d\sigma_z(x)`$. On the Haar part every list of this size has vanishing mass.
2. For the full phase measure $`d\nu(z)\,d\nu_z(x)`$ the normalized information

```math
-\frac{\log\nu_z\{x':Y_p(x')=Y_p(x)\}}{\log l}
```

converges in $`L^1`$ to the indicator of the Haar part. The two parts may be separated measurably in $`(z,x)`$ by singularity. Use zero on failure or when no agreement prime is available.

In particular the conditional Shannon entropy of this digit divided by $`\log l`$ converges in $`L^1`$ over the pair data and prime choice to $`\alpha_z`$. Any uniform estimate by $`O(l^{-\delta})`$ on the largest conditional digit probability, for fixed $`\delta>0`$ off events of vanishing probability, would force a Haar conditional phase law. The theorem leaves open the possible singular component for general observed pairs.

## 2. Proof

1. [The digit](place.md) compares the local modules on a random edge between residue restrictions. Boundedly many primes can affect a fixed hidden place. This transfers the comparison to all the enlarged windows at once, and hence to the prime selected at a pair.
2. [Coincidences](collisions.md) considers replacing $`p`$ by any prime $`q`$ of comparable size. For target frequencies in a fixed bounded family, the pullbacks give bounded multiplicity on characters of the single digit, after a cut of arbitrarily small mass.
3. [Concentration](concentration.md) uses a trigonometric approximation to a test separating the singular part from Haar probability. Parseval on the digit controls the part of the distribution outside the claimed list.

The proof there uses the weighted experiment [(2)](place.md#2-the-digit-at-a-pair). We finish by checking the change to uniform agreement primes. Let $`H_T=\sum_{p\le T}1/p`$ and $`N_T(a)=\sum_{p\le T}1_{\{a\in pK\}}`$. Haar measure on $`K`$ gives

```math
\int |N_T/H_T-1|^2\,da\le 1/H_T.
```

The displacement law is bounded by a constant times Haar in this marginal by product pairs. Thus in total variation the uniform choice, including any convention at $`N_T=0`$, can be replaced by mass $`1/H_T`$ at each agreement prime. Take $`J=\lfloor\log_2 T\rfloor`$. The block $`[2^J,2^{J+1})`$ and those of index below $`\lceil\log J\rceil`$ together have negligible mass since $`H_T\asymp\log J`$ and block $`i`$ has reciprocal sum $`O(1/i)`$. In every remaining block the mass per agreement prime in (2) is comparable to $`1/H_T`$ since $`m_i\asymp 2^i/i`$. This transfers the probability bounds and (14). For the information assertion, uniform integrability follows for either sampling directly by the conditional counting bound in [§3](concentration.md#3-the-information-in-a-digit). Conditional expectation now proves the entropy form.

## 3. Checks

Run `python3 -IB check.py` as a shell command with Python 3.10 or later and assertions enabled. [The diagnostic script](check.py) checks 1,792 comparisons of adjacent subsets including 512 retaining all other users of a place, 1,728 dual rows with 43,200 digit tests and 720 collisions, 4,924 Parseval tests and 6,575 agreement samples. It uses exact finite arithmetic. The probability limits and compactness arguments require the proof above.

OpenAI Codex and collaborating AI agents developed these arguments under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
