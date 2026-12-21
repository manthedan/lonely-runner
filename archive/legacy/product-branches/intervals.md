# Choosing the intervals

[Statements](README.md) · [Freezing coordinates](freeze.md)

This completes the proof of Theorem 2.

## 1. A transition through zero

Suppose (4) holds. The [freezing argument](freeze.md) gives $`a\le.96u_C`$. In particular

```math
a\ge\delta_0 U,\qquad u_C-a\ge.04\delta_0 U.
\tag{15}
```

The following combination is impossible for any $`D\ge d>0`$.

* A subset $`S\subset C`$ uses only exponents at least $`d`$ and has $`.05d<u_S-a<.09d`$.
* Outside $`S`$ there is a reserve of exponents, each at most $`.002d`$, of total size more than $`20D`$.
* Every other exponent outside $`S`$ is at most $`1.01D`$.

Indeed $`a_S>0`$, since otherwise $`\theta_S\le.09d`$ and Theorem 1 gives $`\rho_S\le\theta_S\le u_S-a`$. Any positive $`a_J`$ satisfies

```math
a_J\ge2E_J\ge.2\theta_J
```

by (4) and Theorem 1. As $`\theta_S>.05d`$, we have $`a_S>.01d`$. Append the reserve to $`S`$ one position at a time. At each step the new value stays positive by the bound on the appended exponent and monotonicity of $`\theta`$. The displayed lower bound thus renews itself. When the reserve has been appended, $`\theta_J\ge u_J-a>20D`$ and $`a_J>4D`$. All other exponents outside $`S`$ can now be appended by the same reasoning. This contradicts $`a_C\le0`$.

## 2. A choice robust under deletion

Construct the positions in $`L=\lceil100/\delta_0\rceil`$ groups. Take $`m_i=1000^{i-1}m_1`$ positions in group $`i`$ with $`m_1>10^{14}/\delta_0^2`$ an integer. For their intervals use disjoint intervals inside

```math
(1/m_i,1.005/m_i)
```

with successive gaps at least $`.002/m_i^2`$. This is possible by equally spacing their midpoints and taking sufficiently short intervals. We divide all exponents and $`a`$ temporarily by $`\omega`$. The conditions sought in §1 are homogeneous so we can work with the resulting lengths; in these units $`L\le U\le1.005 L`$.

Call a group rich if the total length of positions retained in $`C`$ there is at least $`\delta_0/100`$. The other groups together have length at most $`1.01`$. There are at least two rich groups since $`u_C\ge100`$. Let $`i`$ be the penultimate rich group. Use the last rich group as reserve and put $`D=1/m_1,\ d=1/m_i`$. The reserve exceeds $`20D`$ and each of its lengths is at most $`.002d`$.

By (15) $`u_C-a\ge4`$. After removing group $`i`$ and all later groups, at most $`2(1.005)+1.01`$ was removed. Thus the earlier groups have sufficient length to select a sum from below within $`1.01D`$ of $`a-H/2`$, where $`H`$ is the retained length in group $`i`$. Use a prefix in any order of the earlier positions. The requested number is positive since $`a\ge100`$.

To complete the selection to within $`.005d`$ of $`a+.07d`$, the group $`i`$ has to supply a sum between $`.49H`$ and $`.51H`$, as $`H\ge\delta_0/100`$. Let $`m`$ be the number of available positions there, so $`m\ge\delta_0 m_i/101`$. For $`m/3\le r\le2m/3`$, the largest and smallest sums of $`r`$ of them differ by at least

```math
r(m-r)\,\frac{.002}{m_i^2}> 2d.
```

Order the positions by their lengths. Between the two extremes one can increase one index at a time by one, keeping the indices strictly increasing. This gives steps at most $`.005d`$. The intervals between the extremes overlap for consecutive $`r`$, since adjoining one length adds at most $`1.005d`$. Their union contains $`[.49H,.51H]`$, as is seen already at $`r=\lceil m/3\rceil,\lfloor2m/3\rfloor`$.

This gives the required sum within $`.005d`$. All lengths used are at least $`d`$ and all available lengths are at most $`1.01D`$. Restoring the common multiplier now gives the impossible combination in §1.
