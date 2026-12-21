# Two harmonic bounds from almost coverage

[Main results and proof index](README.md)

We prove Theorem 1. All intervals and Fourier coefficients use the circle of length one with probability measure.

## 1. A strict reciprocal bound

Let $`I_v=1_{\{\|vt\|\le1/N\}}`$. For $`v\ne w`$, two indicators of the phases $`vt`$ and $`wt`$ lying in intervals have covariance $`O_C(H(v,w)^{-2})`$. Indeed, the frequencies contributing have indices $`jw/g`$ and $`-jv/g`$ in the two phases, where $`g=\gcd(v,w)`$ and $`j\ne0`$. Their individual coefficients are $`O_C(1/(|j|H(v,w)))`$. The estimate includes fixed bounded unions of intervals by addition.

Thus $`\mathbb E X=2`$ and $`\mathbb E X(X-1)=4+o(1)`$. Choose a displacement $`\Delta`$ with expected losses

```math
\sum_v\min(v\Delta,2/N)=1/4.
```

One exists in $`[0,1/(4NM)]`$, where all phases move by $`o(1)`$. The number $`Y`$ of indicators changing at this displacement has mean $`1/2`$, counting both losses and gains. The same calculation gives $`\mathbb E Y(Y-1)\le 1/4+o(1)`$. Thus $`\Pr(Y=1)\ge1/4-o(1)`$. If exactly one changes, one of $`X(t)`$ and $`X(t+\Delta)`$ lies outside $`\{1,4\}`$. By stationarity and almost coverage,

```math
\Pr(X\ge1,\ X\notin\{1,4\})\ge1/8-o(1).
```

For $`j=3,4`$ let

```math
P_j(x)=\frac1x+\frac{(x-1)(x-j)(x-j-1)}{j(j+1)x}
```

with its polynomial continuation at zero. Both quadratics majorize $`1/x`$ on the positive integers. Their average has gap at least $`1/30`$ there except at $`1,4`$, by direct substitution and monotonicity for $`x\ge5`$. Both expectations tend to $`3/4`$ by the two moments above. Hence

```math
\mathbb E[1_{\{X>0\}}/X]\le 3/4-1/240+o(1), \tag{2}
```

where $`0/0`$ is read as zero.

## 2. Projection and deletions

Put $`p_v=I_v/X`$ and let $`P_v`$ denote the orthogonal projection onto functions of $`vt\bmod 1`$, retaining exactly the frequencies divisible by $`v`$. Set $`q_v=p_v-P_vp_v`$. These functions are supported on the corresponding hit set, with $`\widehat q_v(n)=0`$ whenever $`v\mid n`$. By (2) and Cauchy–Schwarz,

```math
\begin{aligned}
  \sum_v\|p_v\|_2^2&\le3/4-1/240+o(1),\\
  \sum_v\|P_vp_v\|_2^2&\ge\frac{\left(\sum_v\langle P_vp_v,I_v\rangle\right)^2}
    {\sum_v\|I_v\|_2^2}
    =1/2-o(1),\\
  \sum_v\|q_v\|_2^2&\le1/4-1/240+o(1).
\end{aligned} \tag{3}
```

For a large fixed $`A`$, use the nonzero frequencies $`kv`$, $`1\le|k|\le AN`$, retaining a set $`D`$ after at most $`\epsilon N^2`$ deletions. Every such frequency is divisible by its owner $`v`$ alone among the speeds, by the height and comparability assumptions. At $`n\in D`$ set $`a(n)=\widehat p_v(n)`$ with $`v`$ its owner. We have $`|a(n)|\le2/N`$ and

```math
\|a\|_{\ell^2(D)}\ge 1/\sqrt 2-
  O(A^{-1/2}+\sqrt\epsilon)-o(1). \tag{4}
```

In fact the retained coefficients of the $`I_v`$ have total squared norm at most two. Those discarded, including the zero coefficients, have total squared norm $`O(1/A+\epsilon+1/N)`$ by the bound $`\min(2/N,1/|k|)`$ for $`k\ne0`$. Pairing the retained coefficients with $`a`$ gives $`1-O(A^{-1/2}+\sqrt\epsilon)-o(1)`$ by (3), as the full pairing gives $`\Pr(X>0)`$.

Now omit at most $`\epsilon N`$ speeds from the third position, leaving $`W`$. Then

```math
\left\|a+\sum_{w\in W}\widehat q_w\right\|_{\ell^2(D)}
  =O(\sqrt\epsilon)+o(1). \tag{5}
```

Before omitting speeds the sum on the left inside the norm is the Fourier transform of $`1_{\{X>0\}}`$ on $`D`$, with norm $`o(1)`$ by almost coverage. The omitted $`p_w`$ sum is bounded by one and supported on a set of probability at most $`2\epsilon`$. Their projections have disjoint spectra on $`D`$ and total squared norm at most $`\sum_{w\notin W}\mathbb Ep_w\le 2\epsilon`$.

## 3. Residue classes force collisions

For $`w\in W`$ and $`n\in D`$ define

```math
m_w(n)=\#\{n'\in D:n'\equiv n\bmod w\},\qquad
r(n)=\frac1N\sum_{\substack{w\in W\\w\nmid n}}(m_w(n)-1).
```

The exclusion of $`w\mid n`$ removes the automatic collisions of harmonics of $`w`$ itself.

We have the bound

```math
\sum_{n\in D,\ w\nmid n}|\widehat q_w(n)|^2/m_w(n)
  \le(2/N)\|q_w\|_2^2.
```

In the coordinates $`t=(j+x)/w`$, $`j`$ uniform modulo $`w`$ and $`x`$ uniform in $`[-1/2,1/2)`$, take the discrete Fourier transform in $`j`$ with probability normalization. For $`n\equiv r\bmod w`$, $`\widehat q_w(n)`$ is the integral of the component at $`r`$ against a unit phase in $`x`$, supported on $`|x|\le1/N`$. Apply Cauchy–Schwarz in $`x`$, average over each occupied residue class and use Parseval in $`j`$.

Using $`\sum_{w\in W,w\nmid n} m_w(n)\le N(1+r(n))`$, a second Cauchy–Schwarz and (3) give

```math
\sum_{n\in D}\frac{\left|\sum_{w\in W}\widehat q_w(n)\right|^2}
{1+r(n)}
  \le 2\sum_w\|q_w\|_2^2\le1/2-1/120+o(1).
```

Replace the numerator by $`|a(n)|^2`$ at total cost $`O(\sqrt\epsilon)+o(1)`$ by (5) and the bounded norms. Comparing with (4), for $`A`$ large enough and then $`\epsilon>0`$ small enough we obtain

```math
0<c\le\sum_{n\in D}|a(n)|^2\,\frac{r(n)}{1+r(n)}
  \le\frac{4}{N^2}\sum_{n\in D}r(n)
```

for some fixed $`c`$. Thus there are at least $`cN^3/4`$ ordered collisions $`n-n'=hw`$ with $`n\ne n'`$ and $`w\nmid n`$. The coefficient bound in (1) holds with $`B=2CA`$. The two owners differ from $`w`$ and must differ from each other by the height hypothesis.

Take a maximal family under the bounds defining $`R_2(B)`$. If it has fewer than $`\min(\epsilon/3,c/8)N^3`$ members, delete all harmonics saturated in either first or second position from the common frequency set, and all saturated third speeds. These deletions are within the allowances above. The surviving collisions must already have been chosen by maximality, a contradiction. This proves Theorem 1.
