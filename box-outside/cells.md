# An exceptional set for the third role

[Theorem](README.md) · [Transfer](transfer.md) · [Rational vectors](arcs.md)

In [Transfer §4](transfer.md#4-two-forms-of-the-sum), fix the data of (11), before any expansion of (9). We construct a set $`E`$ of times of measure

```math
|E|\ll(h/N)H^{-c} \tag{13}
```

for some fixed $`c>0`$, a union of polynomially many intervals. We show that the integral (11) over its complement saves a fixed power of $`H`$. In this chapter use the sign average for (10). The exceptional set is independent of the signs.

## 1. Two rational neighborhoods

Take $`0<\lambda<\min(\epsilon,1)/100`$. Include both of the following sets in $`E`$, using all rational numbers $`t_0`$ and rational vectors $`V`$ with denominator the least positive common denominator, and real lifts.

```math
\begin{aligned}
  \operatorname{den}(t_0)(1+NH h|t-t_0|)&\le H^{1+\lambda},\\
  \operatorname{den}(V)(1+h\|L(st-V)\|)&\le h H^{-\lambda}.
\end{aligned} \tag{14}
```

Here $`\|L a\|=\max_i L_i|a_i|`$ and $`h\asymp_*H`$. Summing lengths over denominators, the first set has measure $`O(H^{2+2\lambda}/(NHh))`$. For the second, group the denominators $`q\asymp Q`$ and the quantities $`1+h\|L(st-V)\|\asymp R`$ dyadically. With $`K=(s_2,-s_1)`$, the integer

```math
k=q K\cdot(st-V)
```

satisfies $`|k|\ll Q H R/h`$. At fixed $`q,k`$ there are at most $`q`$ possible vectors $`qV\bmod q`$, since $`K`$ is primitive. At each such vector the line in the box indexed by $`k`$ takes time $`O(R/(NHh))`$ and is traversed at most once. Indeed lifts differing by integers with the same $`K`$-value differ by an integer multiple of $`s`$. The band thus costs

```math
\ll Q^2(1+Q H R/h)\frac R{NHh}.
```

Since $`Q R\ll h H^{-\lambda}`$, this gives (13) for some positive exponent. Both sets have polynomial interval complexity by the same parameter bounds.

## 2. Removing the low values of the Fourier transform

For the primitive indices $`j`$ at $`z=b\,s\cdot j`$, form

```math
F(V)=\frac1N\sum_{z\in Z}\beta_3(z)e(j\cdot V),
  \qquad F=F_++F_-.
```

Here and below the sum uses the current restriction. Use [the decomposition into cells](../small-cells/README.md#1-the-result) with a sufficiently small fixed $`\xi>0`$, chosen below. The indices are distinct. The side lengths may be increased by fixed factors to enclose the box, changing the normalization by fixed factors. Normalize the coefficients by a common subpower before making the decomposition, then restore this factor. The support of $`F_+`$ is in $`O(H^{2\xi})`$ cells of respective widths $`O(1/L_i)`$.

When $`G_3`$ in (12) uses $`F_-`$ its value at $`u=dt`$ is

```math
\sum_k\psi_3(B_3 e_3 k d/h)\,F_-(b e_3 k d\, st). \tag{15}
```

For each $`a,d`$ include in $`E`$ all times when the modulus in (15) exceeds $`H^{-c_0}`$, for a sufficiently small fixed $`c_0>0`$. In fact $`b e_3 d\, st`$ has the original winding law and the harmonic scale here is $`h/(d B_3 e_3)`$. The probability for each choice is $`\ll (h/(dN)) H^{-2c_0}`$ by the cited theorem and its fixed-band extension. When the scale is bounded, the sum is small pointwise by the Fourier cutoff. Sum in $`d`$ using $`\sum_{d\ll h}1/d\lesssim1`$, and then over subpower choices of $`a`$. The sums have polynomial Lipschitz bound by the scale bounds and the smooth partition. Thus we can use polynomially many equal intervals by taking those meeting each event, with the same estimate for their union by halving the threshold first. This completes (13).

Use the expanded expression (12) on the complement with $`F_-`$. The expansion is valid for this split since the third Fourier argument in (11) is $`b m_3' st`$, so restricting by a cell function commutes with setting $`m_3'=d e_3 k`$. The other two sums satisfy

```math
\int |G_i(u;M)|^2du\lesssim M/N \tag{16}
```

by Parseval and the integer divisor bound on nonzero frequencies $`k w_i`$. Thus this part costs $`\lesssim H^{-c_0}`$ by Cauchy–Schwarz, including the prefactor $`N/M`$ and the summation with weights $`\alpha_\ell/d`$.

## 3. Large cells away from the excluded sets

Use (11) directly for $`F_+`$. Put $`p=b m'_3`$ and let

```math
f_i(\theta)=\frac1N\sum_{v_i}\beta_i(v_i)e(q_3v_i'\theta),
  \qquad i=1,2.
```

The other two factors at fixed multipliers are $`f_i(m_i't)`$ times the tests. We have $`\|f_i\|_2^2\lesssim1/N`$. All three absolute multiplier sizes $`|p|,|m_1'|,|m_2'|`$ are $`\asymp_*H`$. Put $`d_i=\operatorname{den}(m_i'/p)`$. By (9),

```math
\operatorname{lcm}(d_1,d_2)
  =\frac{|p|}{(m'_1,m'_2,p)}
  \ge H^{9/10-o(1)},
```

since the gcd in the denominator is at most $`b`$ times the gcd of all $`m_i'`$. At least one $`d_i`$ exceeds $`H^{2/5}`$.

For each large cell the required times satisfy $`\|L(ps t+\gamma-Z_0)\|\ll1`$ at a fixed shift $`\gamma`$ and an integer vector $`Z_0`$. Take absolute values after forming $`f_i`$. Sum by dyadic ranges for $`d_1,d_2`$ with at least one of the indicated size, dropping the coupling after this restriction. With counting measure on $`p`$ and time measure on $`t`$, apply Cauchy–Schwarz to the two resulting sums in $`m_i'`$. Each squared norm divided by $`h`$ is $`\lesssim1/N`$, and that on the large-denominator side saves a fixed power, by [the dilation estimate](../shifted-strips/README.md#1-the-operator) with $`A=H^\lambda,\ B=H^{1+\lambda}`$.

For precision, the multiplier sizes here can differ from $`h`$ by subpower factors. In the cited proof every bound on $`r,d,l`$ and their primed versions then holds with those losses, and the tests in (1) there can use $`\max|s_i|L_i\asymp NH`$ in place of $`NH`$ by changing fixed constants. In (4) there we still have $`|w|\lesssim D_*^2`$ and $`\|L(wU-z)\|\lesssim D_*`$ for a denominator band $`D_*`$. The integer vector remains unique since $`D_*\lesssim H`$. The two volume and two line bounds lose only subpowers, as does the preimage count in (5) there. Thus on the large side any fixed saving exponent less than $`\min(\lambda,\epsilon,2/5-\lambda)`$ is valid for the squared norm. In particular it is independent of $`\xi`$.

Restoring $`N/h`$ in (11), the cost per cell saves a fixed power even after the square root. Choose $`\xi`$ so small that this absorbs the $`O(H^{2\xi})`$ cells and all subpower losses. This proves the required estimate outside $`E`$.

On $`E`$ we use the **full** third sum in (12). We first treat [large values near rational vectors](arcs.md).
