# Three omitted slopes and a five-prime height bound

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We improve the [fourth-stage bound](../fourth-stage/README.md) on the heights of weighted triples. In the determinant argument we can omit three positions at once by using the possible signs of roots on overlapping sets of coordinates. Integrating a concave bound for the order of vanishing on sections of the cube also improves the two-omission estimates. The resulting height exponent is

```math
\boxed{\widehat b=\frac{5+\rho_8+c_6+f_7+f_8}{6}
  =2.704189443196209\ldots<2.7042,}
```

where

```math
\begin{aligned}
  \rho_8&=\frac{2416}{893},&
  c_6&=\frac{611844975235}{205569990094},\\
  f_7&=\frac{29064087546319}{10302517519851},&
  f_8&=\frac{47316817313997889}{17381517847713381}.
\end{aligned}
```

## 1. Weighted triples

Let $`V`$ consist of at most $`N`$ distinct positive integers bounded by a fixed power of $`N`$. For each ordered triple of distinct elements in a family in $`V^3`$, let

```math
D=\frac{\max(x,y,z)}{\gcd(x,y,z)},\qquad
ax+by+cz=0,\qquad h=\max(|a|,|b|,|c|),
```

with a chosen primitive integer relation, $`abc\ne0`$, and a weight $`0\le w(x,y,z)\le 1/h`$. Use the [weighted assumptions](../height-cap/README.md#2-a-weighted-bound-and-proof-map).

* For some fixed $`\lambda>0`$, $`N^\lambda\le h\le N^{1+o(1)}`$ and each absolute coefficient is $`hN^{o(1)}`$.
* The two largest speeds agree up to a factor $`N^{o(1)}`$ and each pair gcd is $`\gcd(x,y,z)N^{o(1)}`$.
* For each fixed pair $`x,y`$ and positive integer $`n`$ we have $`\sum_{z:\,n\mid c}w(x,y,z)\le N^{o(1)}/n`$, and similarly at both other pairs. All subpower estimates are uniform.

**Theorem.** For every fixed $`\xi>0`$ there is $`\eta>0`$ such that eventually

```math
\sum_{D>N^{\widehat b+\xi}}w\le N^{2-\eta}.
```

For any subfamily of weight at least $`N^{2-o(1)}`$ with $`\log_N D\to\mu`$ and $`\log_N h\to\alpha`$ uniformly, we have $`\mu\le\widehat b`$. When $`\mu\ge\widehat b-2^{-13}`$,

```math
1-\alpha\le
  \frac{6(\widehat b-\mu)}{c_6+f_7+f_8+\rho_8-8}
  \le1.861(\widehat b-\mu).
```

The [recovery argument](recovery.md) proves the theorem. It uses the [three-omission lemma](branches.md), with its bound on the number of labels needed to specify each equation. The [central section calculation](clipping.md) gives the numerical thresholds for two and three omissions. We retain twelve labels on the case determining the exponent and allow thirteen in a separate support case.

## 2. Consequences

* For actual hit weights with the indicated completion cap, the [displacement argument](applications.md#1-at-the-endpoint) removes polynomially large relation heights at $`D\ge N^{\widehat b-o(1)}`$. This gives the corresponding pair exponent in the dense equation alternative, the conditional second moments and the gap estimates.
* The [quantitative application](applications.md#2-quantitative-almost-cover-estimates) gives explicit pair and triple densities and a uniform upper tail estimate for the raw weights of sparse almost covers.
* In [lifting modular ratios](modular.md) we use the new exponent throughout with a fixed positive margin. In particular, $`M\ge N^{2.7042}`$ suffices in [the first box theorem](../modular-lifts/README.md).
* The [mixed third moment formulas](../level-pairs/README.md) hold with every fixed pair exponent $`\mu>\widehat b`$, including $`2.7042`$.

These results leave the Lonely Runner conjecture open.

## 3. Exact checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_clipping.py
python3 -IB check_constants.py
python3 -IB check_recovery.py
```

The [clipping calculation](check_clipping.py) evaluates the order statistics and the signed distances to the midpoint with rational weights. The [constant checks](check_constants.py) cover the determinant thresholds, the weighted and modular comparisons and the numerical applications. The [recovery checks](check_recovery.py) test the support patterns and choices of the missing position. These finite computations supplement the asymptotic proofs.
