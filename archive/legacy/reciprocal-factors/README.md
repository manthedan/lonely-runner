# Two reciprocal factors and a set of small doubling

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Products of two short lists of modular reciprocals cannot frequently land in a polynomially sparse set of small additive doubling. The modulus need not be prime. We allow a varying numerator in each list and arbitrary additive shifts depending on either input separately. The main estimate bounds how many frequencies can have a large bilinear sum, including when the two input lengths are at critical powers of the modulus.

## 1. A counting theorem

Write $`R_Q=\mathbb Z/Q\mathbb Z`$ and use a bar for inversion there. Fix $`0<\epsilon<1`$ and allow $`Q`$ to tend to infinity. Take positive integers $`A,B`$ with

```math
Q^\epsilon\le A,B\le Q^{1/\epsilon}.
```

Use any subsets of the integers in $`[1,A]`$ and $`[1,B]`$ coprime to $`Q`$. On them take integers $`r_a,s_b`$ and arbitrary residues $`u_a,v_b\in R_Q`$. Require

```math
\begin{gathered}
(a,r_a)=(b,s_b)=1,\\
|r_a-\theta a|,\ |s_b-\psi b|\le Q^{o(1)}
\end{gathered} \tag{1}
```

for some real numbers $`\theta,\psi`$ common to their respective lists. These numbers may depend on $`Q`$. Parentheses in (1) mean greatest common divisor.

**Theorem 1.** There exists $`\eta>0`$ depending only on $`\epsilon`$ such that if $`Z\subset R_Q`$ has $`|Z+Z|\le Q^{1-\epsilon}`$ and $`|Z+Z|\le Q^{o(1)}|Z|`$, then for sufficiently large $`Q`$,

```math
\#\{(a,b):r_a s_b\overline{ab}+u_a+v_b\in Z\}
  \le AB Q^{-\eta}. \tag{2}
```

In particular this holds for $`\overline{ab}`$ alone. Taking $`u_a=v_b=0`$ also permits, for example, the ratio of $`\lfloor\theta a\rfloor\lfloor\psi b\rfloor`$ to $`ab`$ on its allowed inputs. No coprimality of a numerator with $`Q`$ is required. The estimate persists if the two subpower allowances are replaced by $`Q^\eta`$, reducing $`\eta`$ if necessary. Indeed failure for every smaller exponent would give a sequence with both allowances subpower and the left side of (2) at least $`ABQ^{-o(1)}`$.

## 2. A spectral theorem

Write $`e_q(t)=\exp(2\pi i t/q)`$. For $`q\mid Q`$ put

```math
S_q(c)=\sup_{\substack{|\lambda_a|\le1\\|\mu_b|\le1}}
  \frac1{AB}\left|\sum_{a,b}\lambda_a\mu_b
e_q(c r_a s_b\overline{ab})\right|.
```

The complex weights and even the subsets used in this sum may depend on $`c`$, with the numerators in (1) fixed on the original domains.

**Theorem 2.** For every fixed $`\delta>0`$ there is $`\sigma>0`$, depending only on $`\epsilon,\delta`$, such that for all sufficiently large $`Q`$ and every $`q\mid Q`$ with $`q\ge Q^\delta`$,

```math
\#\{c\in R_q^\times:S_q(c)\ge q^{-\sigma}\}<q^\delta. \tag{3}
```

We use [Bourgain and Garaev's work on Kloosterman sums](https://arxiv.org/pdf/1309.1124). Their Theorem 3 and its corollary give pointwise bilinear estimates for constant numerators with a restriction near certain powers $`1/(2j)`$ in the power saving corollary. We study the exceptional frequencies instead. We adapt their Theorem 1 argument to (1) and use the multilinear theorem of Bourgain stated in their Lemma 1.

## 3. Deduction of Theorem 1

Assume a count at least $`ABQ^{-o(1)}`$ along a sequence. Majorize the indicator of $`Z`$ by

```math
F(t)=|Z|^{-1}\sum_{z\in Z}1_{Z+Z}(t+z).
```

In the probability convention the Fourier coefficients satisfy

```math
\|\widehat F\|_\infty\le |Z+Z|/Q,\qquad
\|\widehat F\|_1\le \sqrt{|Z+Z|/|Z|}.
```

The second estimate is Cauchy–Schwarz and Parseval. A character of order $`q`$ gives a bilinear average bounded in modulus by $`S_q(c)`$ for the corresponding unit $`c\bmod q`$, absorbing the shifts into the two weights. Thus at least $`Q^{\epsilon-o(1)}`$ characters have this bound at least $`Q^{-o(1)}`$, including the possible contribution of the trivial character. Pass to a single order $`q`$, losing only a divisor factor. Then $`q\ge Q^{\epsilon-o(1)}`$, contradicting (3) with $`\delta=\epsilon/2`$.

**Including a scalar.** We can replace $`r_a s_b\overline{ab}`$ in (2) by $`h r_a s_b\overline{ab}`$ for an integer $`h`$ if $`(h,Q)|Z+Z|\le Q^{1-\epsilon}`$. Indeed a frequency $`l\bmod Q`$ of the majorant uses the bilinear bound at frequency $`hl\bmod Q`$, with the shifts still absorbed into the weights. The multiplicity of this map is at most $`(h,Q)`$, so the same argument still gives at least $`Q^{\epsilon-o(1)}`$ distinct large frequencies.

## 4. Proof guide

* [Fractions and large frequencies](fractions.md) proves the moment estimates and extracts a common set of critical size from the two lists.
* [Many scalar actions](actions.md) finds a set with small doubling nearly preserved by many scalars and passes to a divisor of the modulus.
* [Spreading the scalars](spread.md) finishes the proof by a multilinear estimate and a count of coincidences.
* [Short relations](records.md) gives a consequence for possible third speeds given a pair and lists the limitations.
* [Exact checks](checks.md) illustrates the finite identities.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
