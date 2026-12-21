# Predicting the scale at the last lost prime

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Suppose three returns have a large common displacement. A prime dividing one pair displacement may be lost on passage to the common part. We test the largest such prime below a power of the common part. If that prime grows, it takes many different scales of the pair gcd relative to the triple gcd to account for the returns. In particular all such primes are tight when this gcd ratio is bounded.

## 1. Statement

Take at most $`C N`$ distinct positive integer speeds with arbitrary heights. Use uniform $`t\bmod1`$ and hits $`|v t-n_v|\le T/N`$ with $`n_v\in\mathbb Z`$ and one common real lift. For each ordered triple $`x,y,z`$ of hits at distinct centers $`n_v/v`$, write

```math
\begin{aligned}
  D_{xy}&=(x n_y-y n_x)/(x,y),\qquad d=\gcd(D_{xy},D_{yz},D_{zx}),\\
  G&=(x,y,z),\qquad u=(x,y)/G,\qquad D_0=\max(x,y,z)/G,\\
  f&=|D_{xy}|/d,\qquad p=\max\big(\{l\text{ prime}: l\mid f,\ l\le d^{1-\delta}\}\cup\{1\}\big).
\end{aligned}
```

Parentheses on integers denote gcd. Fix $`A,\kappa,C,T>0`$ and $`0<\epsilon,\delta<1`$. For each ordered $`x,y`$ and each band $`P\le p<P^2`$, $`P=2^{2^j}`$ with $`j\ge0`$ integral, prescribe at most $`(\log P)^{1-\epsilon}`$ intervals $`[b,2b)`$ with $`b>0`$. The prescriptions are independent of time.

**Theorem 1.** For every $`P_N\to\infty`$, the probability that some such triple satisfies

```math
D_0\le N^A,\qquad d\ge N^\kappa,\qquad p\ge P_N,\qquad
u\ \text{belongs to a prescribed interval} \tag{1}
```

tends to zero. The same holds for intervals testing $`z/G`$ instead of $`u`$.

One may use any fixed multiple of the stated number of intervals by reducing $`\epsilon`$. For example, the probability still tends to zero with the last requirement in (1) replaced by

```math
\log u\le (\log p)^{1-\epsilon}.
```

Use consecutive dyadic intervals and reduce $`\epsilon`$. In particular for bounded $`u`$ the whole part of $`f`$ supported on primes at most $`d^{1-\delta}`$ is tight. Indeed the largest such prime is tight by the theorem, and for each fixed prime $`l`$ the probability of $`l^e\mid f`$ on any triple is $`O(l^{-e})`$ by the [individual-pair estimate](../prime-gap/inputs.md#1-projection-to-a-pair). Uniform integrability transfers the probability conclusions to expectations of restricted scores for every nonnegative score system with uniformly integrable total.

## 2. Proof guide

The [late-prime bound](../late-primes/README.md#1-statement) already handles primes above $`(\log N)^{1+\eta}`$ for any fixed $`\eta>0`$. Here the remaining prime may grow arbitrarily slowly and the two anchors may have equal valuation at it. The proof uses a later prime in the common part to bring two candidate third labels to one time. Restoring the largest prime gives a bound on the number of possible smaller choices, a version of [the counting argument for stationary lines](../finite-poles/pairing.md). This permits the use of much earlier agreement tests. The interval hypothesis enters only in excluding two extensions on the same line.

* [Input records](input.md) prepare a narrow window with bounded multiplicity and many choices of later prime.
* [Window estimates](average.md) give level and moment bounds even for slowly growing primes.
* [Pairing](pairing.md) estimates the mass at one state and rules out coincident directions.
* [Reversal](reversal.md) controls the output density with no cost growing with the number of prime scales.
* [Earlier primes](finish.md) concludes the proof.

## 3. Checks

Run the [finite checks](check.py) using Python 3.10 or later with assertions enabled.

```sh
python3 -IB check.py
```

The script samples integer data at 2,431 states having both selected primes 2 and 5. It reverses 11,937 candidates by replacing 5 with 7 up to sign, including 6,866 candidates whose largest prime is 3. It checks the signed displacement change, 131 same-direction comparisons, 30,240 dyadic widths and 120,960 inverse error bounds. The recorded output covers these arithmetic tests. The asymptotic estimates use the proofs above.

The unrestricted problem, including when the relative gcd has many different possible scales, remains open.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
