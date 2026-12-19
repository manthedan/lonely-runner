# Consequences for pairs and additive relations

[Main results and proof index](README.md)

Use the [original medians](README.md), $`b_v=G/\gcd(G,v)`$ and any [minimal retained sublist](joint.md#2-a-minimal-retained-sublist) $`U`$. All conclusions on $`U`$ also hold with prescribed exponents $`m_p`$ under the assumptions of [the weights proposition](weights.md).

## 1. Common factors of two denominators

For $`U'`$ as in [(9)](weights.md),

```math
\frac1{N^2}\sum_{v,w\in U'}\log\gcd(b_v,b_w)
  \le C^2\sum_p\frac{\log p}{p^2}
\sum_{k\ge1}e^{-2\gamma k}<\infty.
```

Indeed both labels must have $`e_p\ge k`$ to contribute the $`k`$-th copy of $`\log p`$. The series is bounded in terms of the constants in (9), independently of $`N`$. By taking the omitted fraction arbitrarily small, this gives

```math
\lim_{D\to\infty}\limsup_N
N^{-2}\#\{(v,w)\in U^2:\gcd(b_v,b_w)>D\}=0.
```

Individual denominators need not be controlled by this argument.

## 2. A large denominator and its number of additive relations

For a positive integer $`z`$ let

```math
r_U(z)=\#\{(x,y,w)\in U^3:z+x=y+w\}.
```

Then

```math
\lim_{D\to\infty}\limsup_N
  \sup_{\substack{z\ge1\\G/\gcd(G,z)>D}}
  \frac{r_U(z)}{N^2}=0, \tag{17}
```

with zero for an empty supremum.

Indeed, let $`p^k\mid G/\gcd(G,z)`$ with $`k\ge1`$. If all of $`x,y,w`$ had $`e_p<k`$ they would all be divisible by $`p^{m_p-k+1}`$, and so would $`z`$, a contradiction. After choosing $`U'`$ from (9), at most $`3\eta N^2`$ triples have one entry outside $`U'`$, since specifying two entries determines the third. For the others the same counting argument gives

```math
r_U(z)/N^2\le 3\eta+3C e^{-\gamma k}/p.
```

Large denominators must have a large prime factor or a large valuation at a bounded prime. Letting $`\eta`$ be arbitrarily small proves (17).

The same argument works for any fixed linear equation $`a_0z=\sum_{i=1}^j a_i x_i`$ with all coefficients nonzero and $`j\ge2`$, using $`G/\gcd(G,a_0 z)`$ instead of $`G/\gcd(G,z)`$. The former is at least the latter divided by $`|a_0|`$. All assertions are uniform in the signs of the fixed coefficients.

For (17) alone the single-prime estimates in [Joint §3](joint.md#3-the-simultaneous-theorem) and [(12)](weights.md#1-the-first-deficient-level) suffice. The exponential bound gives a further uniform statement when the degree threshold can tend to zero.

## 3. One denominator for all popular outputs

Take $`W`$ from [Theorem 3](rational.md) with its constants $`C,\gamma`$. For every real $`F\ge1`$ there is one positive integer $`L_F`$ with

```math
\log L_F\ll_{\eta} F,\qquad
r_W(z)\ge N^2/F\quad\Longrightarrow\quad
G/\gcd(G,z)\mid L_F. \tag{18}
```

In particular every such output is a multiple of $`G/\gcd(G,L_F)`$.

Indeed for every prime power $`p^k\mid G/\gcd(G,z)`$, $`k\ge1`$, the proof of (17) with $`W`$ itself gives

```math
N^{-2} r_W(z)\le 3 C e^{-\gamma k}/p.
```

Thus it suffices to use

```math
L_F=\prod_{p\le 3CF}
p^{\lfloor \gamma^{-1}\log(3CF/p)\rfloor}.
```

The bound on its logarithm follows from $`\sum_{p\le y}\log p\ll y`$ by the binomial coefficient argument in [Rational §2](rational.md#2-the-logarithmic-loss). Integrate this bound against $`dy/y`$ from $`1`$ to $`3CF`$.

If $`E_+(W)=\sum_{z\in W}r_W(z)\ge N^3/F`$, at least $`N/(2F)`$ labels in $`W`$ have $`r_W(z)\ge N^2/(2F)`$, since $`r_W(z)\le N^2`$. These labels all lie in

```math
\frac{G}{\gcd(G,L_{2F})}
  \left[1,\,\frac{CB}{G}\exp(O_\eta(F))\right]
```

where the bracket denotes the positive integers in the interval. This is an implication for the energy **after** selection. An isolated energy lower bound on the original list does not pass to the selection in general.

## 4. Bounded-volume progressions

Write $`U_{>D}=\{v\in U:b_v>D\}`$. The number of additive quadruples of $`U`$ using even one label of $`U_{>D}`$ is at most $`4N\sup_{z\in U_{>D}}r_U(z)`$. Thus in the double limit in (17) their contribution is $`o(N^3)`$.

For any fixed rank $`r`$ and constant $`A`$, $`U_{>D}`$ therefore has vanishing normalized intersection, in that double limit, with any generalized arithmetic progression of rank at most $`r`$ and volume at most $`AN`$. Indeed such a progression is an additive image of an integer box translated by a constant. Its sumset has size at most $`2^r AN`$. Any subset of $`\beta N`$ labels in it has energy at least $`\beta^4 N^3/(2^r A)`$ by Cauchy–Schwarz. This argument also covers unions of boundedly many such progressions.

Consequently on every part of $`U`$ approximable to within any fixed fraction of $`N`$ labels by such finite unions, the individual denominators $`b_v`$ have a vanishing tail of normalized counts. A positive fraction of labels escaping every fixed denominator bound must therefore lie in the part with small additive energy.
