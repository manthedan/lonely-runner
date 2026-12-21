# One squarefree divisor at each ordinary center

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We strengthen the [ordinary prediction experiment](../ordinary-erasure/README.md#3-a-finite-necessary-condition). At each earlier center an observer needs just one divisor of a squarefree modulus, with no multiplicities or earlier timestamps.

## 1. The experiment

Use [the hypotheses and success criteria of Theorems 2 and 3](../ordinary-erasure/README.md#3-a-finite-necessary-condition). In particular $`V`$ consists of at most $`N`$ distinct positive integer speeds and almost covers at radius $`1/N`$. The common sample is $`T`$ uniform modulo a multiple of the observation moduli. For each observer the eligible ordinary centers $`n/v`$ come from a small sublist $`U_i`$. They are ordered by $`s=NB(T-n/v)`$ in a bounded earlier interval with prescribed advance. Make the following two restrictions.

* The observer's modulus $`d_i`$ is squarefree, still supported on its own prescribed set $`J_i`$ of primes with divergent sum of reciprocals.
* Use a deterministic ordering on $`U_i`$, chosen before the sample. At each center use the first speed in this ordering among those giving the center. Record just $`\gcd(n,d_i)`$ for that speed, including the value one when applicable. The observer receives only a fixed number of these divisors in order, with an empty symbol for missing positions. It does not receive the identities or multiplicities of the speeds at a center.

**Theorem 1.** Both finite theorems hold with these restrictions. Thus for almost covers without a positive proportion on any grid of length $`O(N)`$, the observers jointly select one original winner outside their union with probability bounded below, using a low-energy sublist. For almost covers tight on one scale with few pairs of small reduced height they do so with probability arbitrarily close to one. In both cases the mask of each observer may be required to have arbitrarily small volume among residues modulo $`d_i`$, on every input.

## 2. The process

Use the [full process and assumptions](../ordinary-erasure/README.md#1-model) of the ordinary experiment. Choose a measurable label band $`L`$ of finite measure and a prime set $`J`$ with divergent sum of reciprocals. Give the roots independent priorities uniform on $`(0,1)`$ and retain just the ordinary centers with some root in $`L`$. At each such time choose the root of least priority among the ordinary roots in $`L`$. Record the mark

```math
c=(\mathbf1_{\{a_q\in q\mathbb Z_q\}})_{q\in J}
```

of this root. More generally the priorities can be functions of the labels if the minimizing root is unique at almost every time. Call the process of times and these single marks $`Y`$. In both cases priorities are fixed by the original dilation action.

**Theorem 2.** The [singular and absolutely continuous selections and the order-only version](../ordinary-erasure/README.md#2-reduced-observations-and-singularity) hold for this $`Y`$. In particular for any fixed horizon and lead, a test of just the candidate bit sequence and the sequence of observed earlier bit sequences in order detects the points at announced times of the full process. Its independent control using the candidate intensity times the earlier observation law has measure zero.

The single-bit observation does not determine its own division by a prime. The proof uses the full marks for the change of variables and an averaged reconstruction of finite tests. It also allows losses from centers where the chosen root does not survive division.

* [Approximate division](likelihood.md) gives the covariance of the likelihood, the absolutely continuous intensity and the comparison of the selections.
* [Detection and finite observations](detection.md) proves both theorems.

## 3. Checks

Run [the finite checks](check_binary.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_binary.py
```

The first check enumerates priority orderings on simultaneous returns, including partially retained clusters where the initial choice disappears and another root survives. The second verifies the reference volumes for squarefree divisor masks by direct counting over full periods. These checks verify finite identities.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
