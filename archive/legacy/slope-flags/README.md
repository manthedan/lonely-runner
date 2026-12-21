# Reducing the conditional sparse pair problem to exponent one

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The [dual sieve](../slope-dual/README.md) reduces the remaining exponent in the conditional pair problem to one in horizontal dimension two. In higher dimension it gives the same conclusion under a growth hypothesis on the horizontal kernel. We remove that hypothesis in every fixed dimension.

## 1. Results

Use the [conditional sparse pair setting](../slope-dual/README.md#1-conditional-moments). In particular $`W_N`$ has at most $`N`$ distinct positive integer speeds and additive energy $`o(N^3)`$. The smallest speed at each center wins, possibly using a containing list. Write $`Y_{I,J}`$ for the limiting count of ordered winning pairs at distinct centers with scaled errors in the indicated bounded interval families, $`m_I,m_J`$ for the two limiting means and $`Z`$ for the ordinary lattice observations, allowing offsets, fixed principal levels and countable products under the hypotheses there.

**Theorem 1.** If

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J \tag{1}
```

fails, take the factor, sublist $`V`$, scale $`M`$ and divisor $`G`$ of the [integral reduction](../slope-standard/README.md#1-statement). Necessarily

```math
\frac{M}{G}=N^{1+o(1)},\qquad
  \frac{M}{NG}\longrightarrow\infty.
```

In particular (1) holds if, at every observed factor with speed row $`b`$, for some fixed $`\epsilon>0`$,

```math
\sup_{G\mid\gcd(b)}
\#\{v\in W_N:G\mid v,\ N\le v/G\le N^{1+\epsilon}\}
  =o(N).
```

The theorem still permits an obstruction in a subpower range of scales above $`N`$ after the division.

**Theorem 2.** In [the single-factor small-window estimate](../slope-dual/README.md#2-the-small-window-estimate), remove the restriction $`d=2`$ or $`\kappa_N\ge X^\rho`$. Explicitly, take $`1<\mu\le2`$, $`M=N^{\mu+o(1)}`$, $`X=M/N`$ and a set $`V\subset[M/C,CM]`$ of at most $`N`$ distinct positive integers with energy $`o(N^3)`$. Assume $`(v,w)\le X^{o(1)}`$ uniformly outside $`o(N^2)`$ pairs. Take a shrinking horizontal basis $`B`$ of determinant $`1/N`$ in fixed dimension $`d\ge2`$, with integral speed row $`b=a_*B`$, $`\|a_*\|\le M`$. The shortest nonzero $`\|Bj\|`$ for $`b j=0`$ tends to infinity. For uniform $`t`$ modulo one put

```math
\mathcal L(t)=\{(Bj,qN((bj)t-n)): j,n\text{ integral}\}.
```

Let $`A_q`$ count internally elected hits in $`V`$ with $`|vt-m|\le1/(qN)`$ and $`S_q(R)`$ be the event that $`\mathcal L(t)`$ has a nonzero point of length at most $`R`$. Then for any fixed $`K,R>0`$,

```math
\lim_{q\to\infty}\limsup_N q^2\mathbb E
  \left[(A_q)_2\,\mathbf1_{\{A_q\le K\}}\,
  \mathbf1_{S_q(R)}\right]=0. \tag{2}
```

Theorem 1 follows from Theorem 2 by [the same deduction](../slope-dual/README.md#2-the-small-window-estimate), using the [upper bound two](../slope-sieve/README.md#1-statements). The scale in the integral reduction has $`M/(NG)\to\infty`$ by its gcd estimate. The retained list has positive limiting mean and the divided speeds are all comparable to $`M/G`$.

## 2. How to handle more short coordinates

Use the notation of the dual sieve, including $`s=d+1`$, $`\delta=q^{-1/(2d)}`$ and the weighted pair mass with cap $`K`$. Write $`r=(v,w)`$, $`v=r a`$, $`w=r c`$ with $`v>w`$. At displacement $`D`$ the multiplier method gives $`D=P E`$, with $`P`$ supported on primes of $`r`$ and $`(E,r)=1`$. At a selected lift the sparse centers arise from

```math
\theta=s_0/v,\qquad c s_0=P+a t_0,\qquad m_v=E s_0,\quad m_w=E t_0.
```

The proof extracts $`e\mid E`$ and uses a basis of the dual lattice $`\Gamma_e^*`$. A line in the structural lattice gives many small dual vectors in its annihilator. In the dual basis, the integer to which the divisor sieve applies is

```math
y'=\sum_i c'_i n_i=(E/e)\ell,
```

where $`\ell`$ is a vertical integer in the actual dual lattice. The issue addressed here is a prime $`p\mid\ell`$ for which the first coefficient prime to $`p`$ acts on a short side. When $`p`$ is much larger than this side, an actual primal combination has horizontal index divisible by $`p`$ in the argument with two short sides. In arbitrary dimension we obtain a drop of rank modulo $`p`$ instead.

1. [Common factors](cofactors.md) uses shifts at a single prime power to bound the part of $`r`$ missing from the coefficients of the long **horizontal** axes. This is a statement about the original progression, before the separate selection of long axes in the dual sieve.
2. [A subspace of short points](projection.md) turns the divisibility into a rank loss. A linear exclusion in choosing the dual vectors supplies a further short direction outside the subspace with the rank loss.
3. [Dividing out zero-speed combinations](quotient.md) leaves either one actual structural hit or two at distinct centers. Only powers of the size of the short vectors and $`\log X`$ are lost.
4. [Rank loss in a box](count.md) gives a summable probability bound. For two vectors the calculation uses lines in the plane modulo a prime.
5. [Integration with the dual sieve](finish.md) specifies all parameter choices and the remaining changes in the proof of (2).

## 3. Finite checks

Run on Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_common.py
python3 -IB check_quotient.py
python3 -IB check_boxes.py
```

The [common-factor checks](check_common.py) cover 219,596 valuations and 42,608 coefficient identities. The [quotient checks](check_quotient.py) cover 5,280 rank-one systems and 4,071 rank-two systems. The [box checks](check_boxes.py) count 3,888 residue-line boxes and 11,600 independent pairs with a rank drop. These illustrate the arithmetic. The proof of the estimates is in the text.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
