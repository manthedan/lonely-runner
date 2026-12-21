# Sampling nilsequences at rational grids

[Main results and proof index](README.md)

Use the [single-variable inputs](inputs.md). Fix $`C\ge1`$ and bounds on nilsequence complexity, with degree at most $`d\ge1`$. Put

```math
M_0=\left\lceil N^{1/\sqrt{\log\log N}}\right\rceil.
```

In particular $`M_0=N^{o(1)}`$ and every fixed power of the divisor function on any fixed polynomial range is $`o(M_0)`$. For the latter observation, factor an integer at $`(\log N)^{1/2}`$. The smaller primes contribute $`\exp(O(\sqrt{\log N}\log\log N))`$ and there are $`O(\log N/\log\log N)`$ larger prime factors with multiplicities.

**Sampling lemma.** There is a fixed $`K`$ such that for every integer $`P\ge N^K`$ and every nilsequence $`\Psi`$ as above, all but $`N^{o(1)}`$ integers $`1\le q\le N^C`$ obey the following estimate. For every $`0\le b<P/q`$ and every integer length $`P/N^{C+2}\le L\le P/q`$,

```math
\left|\mathbb E_{0\le j<q}\mathbb E_{z\in[L]}
\Psi(\lfloor jP/q+b\rfloor+z)
  -\mathbb E_{n\in[P]}\Psi(n)\right|\ll M_0^{-1}. \tag{1}
```

Values beyond $`P`$ can instead be wrapped modulo $`P`$ into $`[P]`$. The exceptional set is the same for all offsets and lengths. Bounds are uniform in $`P`$ and in all parameters except $`C`$ and the fixed complexity bounds.

## 1. Parameters

Choose integers $`B>3C+10`$ and $`K>(d+3)B+10`$. Apply GT Theorem 1.19 to $`[P]`$ with the displayed $`M_0`$ and a sufficiently large **fixed** $`A`$. Use $`M,\varepsilon,h,\gamma,H,X',r`$ and the finitely many covers from [the inputs](inputs.md#3-finite-covers-for-the-rational-factors). Thus $`M=N^{o(1)}`$ uniformly. Below all powers in $`M^{O(1)}`$ are independent of $`A`$. We explain the order of choices in §4.

Set $`J=M^4`$ and $`W=\lfloor P/N^B\rfloor`$. For each $`q`$ let

```math
\mathcal W_q=r\mathbb Z\cap[P/q-W,P/q].
```

These sets have size $`(1+o(1))W/r`$. On each cover use an equidistribution tolerance $`\delta=M^{-E}`$, with a fixed $`E`$ so large that its reciprocal dominates the basis rationalities and the test Lipschitz norms times $`M^3`$.

We need two assertions about $`h`$.

1. On every progression $`n=n_0+rj`$ inside $`[P]`$ with $`j\in[L']`$, $`L'\ge P/(3rJ)`$, it is $`\delta`$-equidistributed on each cover.
2. Apart from $`N^{o(1)}`$ denominators $`q`$, all but an $`M^{-2}`$ fraction of $`w\in\mathcal W_q`$ have the following property simultaneously on every cover. On every progression $`n=n_0+wj`$ inside $`[P]`$ with $`j\in[L']`$, $`L'\ge q/(3J)`$, the sequence $`h(n)`$ is $`\delta`$-equidistributed.

We set aside $`q\le M^{E'}`$ throughout for a sufficiently large fixed $`E'`$ chosen in §4.

## 2. Failure on progressions

For either assertion, failure on the progression with step $`w`$ gives by GT Theorem 2.9, the ordinary-power conversion and passage from the cover a nonzero horizontal character $`\eta`$ of $`H/\Gamma_H`$ of modulus $`M^{O(1)}`$ in $`X'`$. Write

```math
\eta(h(n))=\sum_{i=0}^d\alpha_i n^i\pmod1.
```

This is a polynomial also by the adapted basis $`Y`$ in [the inputs](inputs.md#3-finite-covers-for-the-rational-factors). The bounds read

```math
\left\|w^j\sum_{i=j}^d\binom{i}{j}\alpha_i n_0^{i-j}\right\|
  \le M^{O(1)} Q^{-j},\qquad 1\le j\le d, \tag{2}
```

where $`Q=P`$ for the first assertion and $`Q=q`$ for the second. The factors $`3rJ`$ or $`3J`$ are included in the powers of $`M`$. We always have $`|n_0|\le P`$.

A nonzero character of modulus $`M^{O(1)}`$ cannot satisfy

```math
\|\alpha_i\|\le M^{O(1)}P^{-i}
  \quad(1\le i\le d). \tag{3}
```

Indeed on the initial interval of length $`\lfloor P/M^{E''}\rfloor`$ for a sufficiently large fixed $`E''`$, the corresponding exponential has mean of modulus at least $`1/2`$. Its Haar mean vanishes and its Lipschitz norm in $`X'`$ is $`M^{O(1)}`$ directly by the chain metric. This contradicts total $`M^{-A}`$-equidistribution for large fixed $`A`$.

For the first assertion $`w=r\le M`$. Multiply (2) by $`r^{d-j}`$ for each $`j`$ and translate the polynomial back by $`-n_0`$. The bounds after translation are $`M^{O(1)}P^{-i}`$ since $`|n_0|\le P`$ and integer parts translate to integers. This gives (3) for $`r^d\eta`$, proving the first assertion.

For the second assertion, there are only $`M^{O(1)}`$ possible $`\eta`$. If a denominator fails, one character witnesses (2) for at least an $`M^{-O(1)}`$ fraction of its $`w`$, allowing $`n_0`$ to vary with $`w`$. Fix one such character and consider all its failing denominators together.

## 3. Descending the coefficients

Suppose we have reached degree $`j`$, descending from $`d`$ to $`1`$. The character may have been multiplied by a positive integer $`M^{O(1)}`$, fixed across the remaining denominators. All higher coefficients now satisfy (3), and (2) persists with enlarged powers of $`M`$ on the original witnessing steps. Removing the higher terms in the $`j`$th inequality costs $`O(M^{O(1)}q^{-j})`$, since $`w\le P/q`$ and $`|n_0|\le P`$. Hence for every remaining $`q`$,

```math
\|\alpha_j w^j\|\le M^{O(1)}q^{-j}
  \quad\text{on at least an }M^{-O(1)}
\text{ fraction of }\mathcal W_q. \tag{4}
```

If any denominator remains, use just one of them to get an approximation

```math
m\alpha_j=a+\lambda/P^j,\qquad
a\in\mathbb Z,\quad 1\le m\le M^{O(1)},\qquad
|\lambda|\le M^{O(1)}N^{Bj}. \tag{5}
```

Here is the argument. Let the witnessing fraction be at least $`\sigma=M^{-O(1)}`$ with a fixed power. Take $`E'`$ large enough that the tolerance in (4) is at most $`\sigma/100`$. On the circle test by $`(1-10\|t\|/\sigma)_+`$. The mean on this progression of steps exceeds the Haar mean by at least $`\sigma/2`$, and the Lipschitz norm is $`O(1/\sigma)`$. Apply GT Theorem 2.9 on the circle with the filtration constant through degree $`j`$, tolerance a sufficiently small constant times $`\sigma^2`$ and length $`|\mathcal W_q|`$. In the parametrization $`w=w_0+rn`$ the top binomial coefficient is $`j!r^j\alpha_j`$. Absorb the bounded character, $`j!`$ and $`r^j`$ into $`m`$, and use $`|\mathcal W_q|\gg P/(rN^B)`$. This gives (5).

Fix that single $`m,\lambda`$ throughout this degree. For every surviving $`q`$ put

```math
f(y)=\lambda(y/P)^j,\qquad
I_q=[P/q-W,P/q].
```

On the witnessing steps in $`I_q`$, (4) yields $`\|f(w)\|\le\Delta`$ with $`\Delta=M^{O(1)}q^{-j}`$ after multiplication by $`m`$. Suppose $`\lambda\ne0`$. The derivative has constant sign and its absolute value varies by a factor at most two on $`I_q`$ since $`qW/P=o(1)`$. Write $`R`$ for the length of the image interval. The witnessing fraction is at most

```math
O\left(\Delta(1+1/R)+(1+R)r/W\right).
```

In fact the image meets at most $`O(1+R)`$ integer neighborhoods of radius $`\Delta`$, each with preimage length $`O(\Delta W/R)`$. The count of multiples of $`r`$ in each preimage is at most its length divided by $`r`$ plus one.

By (5) and the choice of $`K`$ the last term is $`O(N^{-1})`$. For large fixed $`E'`$ the $`O(\Delta)`$ term is smaller than $`\sigma/4`$. Thus $`R\le M^{O(1)}q^{-j}`$. Comparing one witness to the endpoint $`P/q`$ gives

```math
|\lambda-uq^j|\le M^{O(1)}
  \quad\text{for some }u\in\mathbb Z. \tag{6}
```

This also holds when $`\lambda=0`$. The denominators giving a nonzero $`u`$ belong to the union of the divisor sets of $`M^{O(1)}`$ nonzero integers within this distance of $`\lambda`$. All these integers have size $`N^{O(1)}`$ by (5), so at most $`N^{o(1)}`$ denominators are lost. For every other survivor (6) gives $`|\lambda|\le M^{O(1)}`$. Multiplying the character by $`m`$ proves (3) at degree $`j`$ while preserving the higher bounds. It also preserves (2) on all original witnesses with another polynomial loss, as required.

At the end any survivor would violate the prohibition on (3). Taking the union over the polynomially many characters still loses only $`N^{o(1)}`$ denominators. This proves the second assertion.

## 4. Order of constants

All bounds above have fixed exponents. First fix $`B,K`$ and the exponents of the cover bounds, hence $`E`$. The passage to (2) and pigeonholing give fixed initial exponents for (4) and $`\sigma^{-1}`$. At each of the $`d`$ stages the circle theorem gives new exponents depending only on these and $`d`$. The only uses of $`q>M^{E'}`$ are to make the blocks long and the tolerances small compared with the fixed witnessing fractions. We may therefore take $`E'`$ after the finite recursion, and $`E''`$ and $`A`$ after that to contradict (3). The exponent in $`M\ll M_0^{O_A(1)}`$ may depend on these choices. This causes no loss since $`M`$ remains $`N^{o(1)}`$.

## 5. Comparison of averages

Divide $`0\le j<q`$ into blocks indexed by $`0\le l<J`$ according to $`j/q\in[l/J,(l+1)/J)`$. Discard the last index $`j=q-1`$ at cost $`O(1/q)`$, so the two conventions beyond $`P`$ agree for the remaining samples. Take one good $`w\in\mathcal W_q`$. In the inner mean of (1) replace $`\lfloor jP/q+b\rfloor`$ by $`jw+\lfloor b\rfloor`$. This costs

```math
O((qW+1)/L)=O(N^{-1})
```

by overlap of the integer intervals. All new indices $`n=jw+\lfloor b\rfloor+z`$ lie in $`[P]`$.

In block $`l`$ freeze $`\varepsilon`$ at $`a_l=\varepsilon(1+\lfloor Pl/J\rfloor)`$. The error is

```math
O\left(M(1/J+1/q+qW/P+1/P)\right)\ll M^{-2}
```

by smoothness and right invariance. At fixed $`z`$ the rational coset $`b_c\Gamma=\gamma(n)\Gamma`$ is constant since $`r\mid w`$, with $`c=\lfloor b\rfloor+z\bmod r`$. The block length is at least $`q/(3J)`$. The second assertion in §1 permits replacing the mean by

```math
I_{lc}=\int_{H/\Lambda_{b_c}}
F(a_l u b_c\Gamma)\,du
```

at cost at most $`M^{-3}`$. Averaging $`z`$ and the blocks now gives the uniform average of the $`I_{lc}`$ to within $`O(M^{-2}+r/L+J/q)`$, by the discrepancies in lengths.

In the full mean on $`[P]`$ use the blocks $`l=\lfloor J(n-1)/P\rfloor`$, freeze at the same $`a_l`$, and separate $`n`$ modulo $`r`$. Each progression has length at least $`P/(3rJ)`$. The first assertion in §1 gives the same integrals and an error $`O(M^{-2}+rJ/P)`$. This proves (1).
