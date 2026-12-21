# Two and three harmonic degree bounds have different thresholds

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

In a comparable-speed almost cover with all pair heights much larger than $`N`$, one can find order $`N^3`$ short relations with two harmonic degree bounds. Can one add the third bound? We show that two do not imply three even among sparse sets of $`N`$ comparable positive integers of polynomial size with the same height condition. We prove distinct sharp thresholds for these degree bounds in a random model. The examples miss a limiting proportion $`e^{-2}`$ of the times, so the question under almost coverage remains open.

## 1. The harmonic degree conditions

Use $`N`$ distinct positive integer speeds $`V`$, common initial position zero, and normalized Lebesgue measure on $`\mathbb R/\mathbb Z`$. Write

```math
X(t)=\#\{v\in V:\|vt\|\le1/N\},\qquad p_N(V)=\Pr(X=0),\qquad
H(v,w)=\max(v,w)/\gcd(v,w).
```

For fixed $`B\ge1`$ consider ordered relations with distinct speeds

```math
k v-k' v'=h w,\qquad
1\le|k|,|k'|,|h|\le BN. \tag{1}
```

The coefficients are integers and need not be primitive. The three harmonics are $`(v,k),(v',k'),(w,h)`$, in that order.

For $`s=2,3`$, let $`R_s(B)`$ be the largest size of a set of distinct relations (1) with the following bounds, applied separately in each position.

* Each prescribed harmonic in the first $`s`$ positions occurs at most $`N`$ times.
* For $`s=2`$, each prescribed speed $`w`$ in the third position occurs at most $`N^2`$ times.

Thus a positive lower bound on $`R_s(B)/N^3`$ survives deletion of any $`o(N^2)`$ harmonics in each of the first $`s`$ positions and any $`o(N)`$ third speeds. Conversely, if $`R_s(B)=o(N^3)`$, take a maximal family under the degree bounds. Deleting its saturated vertices in these positions leaves only $`o(N^3)`$ relations, all from the chosen family.

**Theorem 1.** Suppose $`V\subset[M,CM]`$ for a fixed $`C`$, and

```math
\min_{v\ne w} H(v,w)/N\longrightarrow\infty.
```

If $`p_N(V)\to0`$, then $`R_2(B)\gg_C N^3`$ for some $`B`$ depending only on $`C`$.

[The proof](leakage.md) assigns a fraction $`1/X`$ to each active speed and projects away its own harmonics. A strict reciprocal moment bound forces many more collisions among the remaining frequencies than would be available after saturating only a small family.

## 2. Exact thresholds in a random translated interval

Write $`L=\log\log N`$ and take a deterministic $`\ell=\ell_N\to\infty`$ with $`\log\ell=O(L)`$. Put

```math
K=\lceil N\ell\rceil,\quad M=N^5,\quad V=M+A
```

where $`A`$ is a uniform $`N`$-element subset of $`\{1,\ldots,K\}`$. For $`s=2,3`$ define

```math
\rho_s+\rho_s^s=1,\quad 0<\rho_s<1,\qquad
\tau_s=\rho_s^s+s\rho_s-s-s\log\rho_s.
```

These give $`\tau_2=0.58045\ldots`$ and $`\tau_3=0.51139\ldots`$.

**Theorem 2.** For each $`s`$ the following hold with probability tending to one.

1. If $`(\log\ell-\tau_s L)/\sqrt L`$ is bounded above, then $`R_s(1)\gg N^3`$. The implicit constant may depend on the upper bound.
2. If $`(\log\ell-\tau_s L)/\sqrt L\to+\infty`$, then $`R_s(B)=o(N^3)`$ for every fixed $`B`$. In fact, deleting $`o(N^2)`$ prescribed harmonics in the first $`s`$ positions leaves only $`o(N^3)`$ relations.

All these lists satisfy the height condition of Theorem 1. In probability their additive energy is $`o(N^3)`$ and their miss probability tends to $`e^{-2}`$.

**Corollary.** With $`\ell=(\log N)^{11/20}`$ there exist deterministic lists satisfying these last conclusions with $`R_2(1)\gg N^3`$ and $`R_3(B)=o(N^3)`$ for every fixed $`B`$. Use Theorem 2 for the first finitely many positive integers $`B`$, then let that number grow sufficiently slowly. Even the bare third-speed bound survives in the first assertion. Thus a proof for almost covers that first establishes the two harmonic bounds and then tries to deduce the third from them and the height and sparsity assumptions needs additional information.

## 3. The calculation

Every relation in this example has $`h=k-k'`$. Write $`k=ga,k'=gb`$. Given $`g`$, the gain from allowing common factors is measured by the number of primes one can choose from a typical coefficient. The remaining $`s-1`$ coefficients each need an atypically small number of additional prime factors. The exponent of this tradeoff, with fraction $`\alpha`$ of the primes assigned to $`g`$, is

```math
H_0(\alpha)-(s-1)I(1-\alpha),\quad
H_0(x)=-x\log x-(1-x)\log(1-x),\quad I(x)=1-x+x\log x.
```

Differentiation gives the maximum $`\tau_s`$ at $`\alpha=1-\rho_s`$. We use a sieve for the upper bound and construct a family attaining the exponent for the lower bound.

* [The upper bound](upper.md) counts all relations after removing harmonics having too many small prime factors. It includes both signs, all multipliers, and common divisors almost as large as $`N`$.
* [The lower bound](lower.md) prescribes the exact prime supports on a common set of small primes. The choices give comparable degrees within each class of coefficients. Independent thinning followed by deleting overloaded vertices gives the simultaneous bounds.
* [The random lists](model.md) verifies the remaining claims directly in the original time variable.

## 4. Checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_profiles.py
python3 -IB check_edges.py
```

The checks test finite identities and multiplicities. The asymptotic assertions use the proofs above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
