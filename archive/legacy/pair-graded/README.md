# Large pair counts from several intervals of primes

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We strengthen the [equal-energy examples](../pair-counterexample/README.md) by choosing progression steps with controlled numbers of prime factors in many intervals. This yields larger deviations and smaller summable energies. In one version we can also keep the integers within a polylogarithmic factor of the sequence length.

## 1. Results

Use the [definitions of additive energy and the pair statistic](../pair-counterexample/README.md#1-results),

```math
\begin{aligned}
  W_N&=\{a_1,\ldots,a_N\},\\
  E(W_N)&=|\{(x,y,z,w)\in W_N^4:x-y=z-w\}|,\\
  F_{W_N}(t,s)&=\frac1N\sum_{\substack{x,y\in W_N\\x\ne y}}
    \mathbf1_{\|t(x-y)\|\le s/N}.
\end{aligned}
```

Here $`t`$ is uniform on the circle. Write $`\log_j x`$ for the $`j`$th iterated natural logarithm. For large $`x`$ let $`G(x)`$ be either a fixed constant $`C\ge1`$ or $`\beta\log_4 x`$ with $`0<\beta\le1`$. Put

```math
L(x)=\sqrt{\frac{\log_2 x\,G(x)}{\log_3 x}}.
```

**Theorem.** Choose $`\nu\in\{1,2\}`$ and constants $`c,\sigma>0`$ with

```math
c+3\sigma<\sqrt{2\nu}.
```

Let $`\psi`$ be either of

```math
\psi(x)=\frac{2}{3\log x}\exp(-c L(x)),\qquad
\psi(x)=\frac{2}{3\log x\,(\log_2 x)^b},\quad b>1.
```

For either choice there are two strictly increasing sequences of positive integers with

```math
E(W_N)\sim N^3\psi(N),\qquad
\sum_N\frac{E(W_N)}{N^4}<\infty.
```

For the first sequence almost every $`t`$ gives $`F_{W_N}(t,s)\to 2s`$ for all $`s>0`$, with [Poissonian correlations of all orders and joint exponential gap laws](../random-pairs/README.md#1-results). For the second almost every $`t`$ gives

```math
F_{W_N}(t,e^{-\sigma L(N)})\ge e^{\sigma L(N)}
  \qquad\text{infinitely often}.
```

Both sequences satisfy the following bounds. In the second line one may prescribe any fixed $`\epsilon>0`$ in advance.

```math
\begin{aligned}
  \nu=1:\qquad &a_N\le N\exp\left(O\left(
    \frac{\log_2 N\,e^{G(N)}}{G(N)}\right)\right),\\
  \nu=2:\qquad &a_N\le N\exp\left(O\left((\log_2N)^{1+\epsilon}\right)\right).
\end{aligned}
```

For example $`\nu=2`$ and $`G(x)=\log_4 x`$ permit any $`0<c<2`$ with a suitable positive $`\sigma`$. With $`\nu=1`$ and $`G`$ constant, both sequences satisfy $`a_N\le N(\log N)^{O(1)}`$. Taking a sufficiently large fixed $`G`$ in this case gives any prescribed positive constants in front of $`\sqrt{\log_2 N/\log_3 N}`$ in both exponentials.

## 2. Argument

The progression steps come from the prime ranges used in lower bounds for Gál sums. The two choices of $`\nu`$ correspond to using squarefree steps or allowing prime squares, as in [de la Bretèche and Tenenbaum, §2.2](https://arxiv.org/pdf/1804.01629#page=5). We prove all estimates needed here directly. The key comparison uses two different sums on the same family. The energy depends on the ordinary gcd of two steps. The pair count depends instead on the product of their gcds with a random denominator. Every exchange of primes between two steps has greater weight in the latter sum.

1. [Choosing the steps](steps.md) gives bounds for the two sums and controls the size of the steps.
2. [Choosing the blocks](sequence.md) balances the energy and recurrence estimates and applies the [earlier block construction](../pair-counterexample/blocks.md). It also checks the [positive example](../pair-counterexample/random.md) at the new energies.

## 3. Finite checks

The [exact checker](check_steps.py) enumerates exchange counts and compares the product formulas directly against all denominator residues for several small families. No asymptotic estimate relies on this finite calculation. Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_steps.py
# Local prime exponents 63
# Exchange comparisons 17667, fresh counts 108
# Global step pairs 237, denominator residues 7095390
```
