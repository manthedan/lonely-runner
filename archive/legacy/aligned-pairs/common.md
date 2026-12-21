# Gaps inside one residue

[Results](README.md) · [Averaging](means.md)

Work on a fixed positive piece. In the ordinary cell of $`Z`$, for a root $`x`$ and $`j\ge1`$, let $`g_{l,j}(x)`$ be the gap in time from $`x`$ to the $`j`$th point after it with the same residue modulo $`l`$. Put the gap equal to infinity if there is no such point. All times are distinct and the list locally finite almost surely by the first two moment assumptions. We claim that for fixed $`0<a<b<\infty`$,

```math
\limsup_*{\mathcal M}_{N,J,R}
  \left(\sum_{\substack{x\in Z\\z_x\in K,\ |s_x|\le D}}
  1_{\{a\le g_{l,j}(x)\le b\}}\right)=0. \tag{5}
```

For $`R`$ large the integral over translations in (3) allows us to use the upper bound

```math
\frac{D}{V}\sum_{\substack{x\in Z\\ z_x\in K,\ |s_x|\le 2V}}
1_{\{a\le g_{l,j}(x)\le b\}} \tag{6}
```

before translation. Indeed each root occurs over an interval of shifts of length at most $`2D`$. We compare with the same count on disjoint ranges of the gap.

## 1. Changing the common prime

Fix $`C\ge2`$. Given $`l\in\mathcal P_N`$ choose a uniform prime $`k\in[Cl,2Cl]`$. Write $`t=k/l`$. Use the [common compression argument](../aligned-neighbors/compression.md#1-a-common-change), this time increasing the scale.

At a root with residue $`i`$ modulo $`l`$, subtract this residue lifted at $`l`$ alone, scale by $`t`$, then translate by a uniform residue modulo $`k`$ lifted at $`k`$ alone. Use the [residue tests](../aligned-neighbors/tilts.md#3-local-tests-at-a-residue) even when $`k>l`$, adding all the corresponding admissible coordinates to the base before the partition. The proof there applies verbatim for any fixed $`C`$. Indeed the local comparisons and permutations hold for all distinct primes, and the marginal on $`k`$ is dominated by a constant times harmonic measure up to the increased upper cutoff by the prime number theorem and Mertens' theorem. The total cost in the integral with (6) of a failed residue test is $`o_N(1)`$ at fixed $`R,J,C`$. Explicitly, the first intensity bounds the cost before the factor $`l^n/B(\lambda)`$ by the integral of $`4Dc`$ times $`1_{E_l(\lambda)}`$ times the fraction of failed residues. The fraction is in the base, so (2) cancels the normalization. Its averaged mean on the compact width range tends to zero as claimed.

On success every tested short vector survives and its length is multiplied by $`t^{1/r_i}`$ in factor $`i`$ as in the cited compression argument. Every image belongs to the preimage of the target hyperplane at $`k`$. In particular the target satisfies $`F_k(\lambda')`$ with

```math
\lambda'=\lambda-\log t,\qquad h'=th,\qquad V'=t V,
  \qquad \frac{k^n}{B(\lambda')}=\frac{l^n}{B(\lambda)}.
```

Here the subscript in $`r_i`$ is a lattice index. Every point in the root's entire residue class corresponds exactly to a point in the new residue class. Thus

```math
g_{k,j}(x')=t g_{l,j}(x).
```

Summing over the source residues and averaging the target ones gives the exact multiplier $`l/k=1/t`$ on target roots by [the root identity](../mixed-neighbors/compare.md#2-the-changes-at-an-ordered-pair). It changes $`D/V`$ into $`D/V'`$. The measures on the three logarithmic parameters are preserved. Dropping the source restrictions, the resulting upper bound thus counts (6) with $`l`$ replaced by $`k`$ and the gap interval replaced by

```math
[Ca,2Cb].
```

It uses the new parameters throughout, with the event $`F_k(\lambda')`$ in place of $`E_k(\lambda')`$.

## 2. Moving the averaging ranges

For any interval $`U\subset(0,\infty)`$ put

```math
{\mathcal R}_k(U;V)=
  \frac{D}{V}
\sum_{\substack{x\in Z\\ z_x\in K,\ |s_x|\le2V}}1_{\{g_{k,j}(x)\in U\}}.
```

Let $`{\mathcal T}_{N,J,R}(U)`$ be the integral (3) with $`k`$ in place of $`l`$, using $`F_k(\lambda)`$ instead of $`E_l(\lambda)`$, and with $`{\mathcal R}_k(U;V)`$ replacing the entire average over shifts. It is additive on disjoint intervals up to the common bound

```math
{\mathcal T}_{N,J,R}((0,\infty))
  \le 4Dc(1+1/N)^n \tag{7}
```

by (2) and the intrinsic first intensity.

All the shifts of the three logarithmic averages cost $`O_{C,D,c}(R^{-1}+J^{-1})`$ in the upper limit in $`N`$. Indeed each rectangle of parameters is enlarged by at most $`\log(2C)`$ at either end in each coordinate. Bound the integrals over the added parts as in (7), per prime and parameter using the conditional expectation at almost every width. The constants here may depend on $`C`$.

The distribution of $`k`$ in §1 assigns mass at most

```math
\frac{8}{A_N k}
```

to each $`k`$ for all sufficiently large $`N`$ depending on $`C`$. Indeed sum over $`k/(2C)\le l\le k/C`$, bounding $`1/l`$ by $`2C/k`$, and the number of choices of $`k`$ at each such $`l`$ from below by $`(1-o(1))k/(2\log k)`$. The prime number theorem gives at most $`(1+o(1)) k/(C\log k)`$ terms. The mass outside $`\mathcal P_N`$ tends to zero by the same bound on a fixed relative enlargement of the upper endpoint. It costs $`o_N(1)`$ by (7) in its per-prime form.

If $`L_{N,J,R}`$ denotes the left integrand averaged in (5), we have proved

```math
\limsup_N\left(L_{N,J,R}-8{\mathcal T}_{N,J,R}([Ca,2Cb])\right)
  \le O_{C,D,c}(R^{-1}+J^{-1})
```

for large $`R,J`$. Choose any $`m`$ fixed constants $`C`$ making these $`m`$ intervals disjoint. Add the inequalities, use (7) before taking further upper limits and divide by $`m`$. This bounds the upper limit in (5) by $`32Dc/m`$. Sending $`m`$ to infinity proves (5).

## 3. Clipping

In the translated sample, discard the event that the entire count of $`X`$ in $`W_0`$ exceeds $`M`$. Its contribution to the average of $`S_{f,L}^+`$ is at most $`2DcL/M`$ by the first intensity. On the complementary event every contributing pair occurs, in chronological order, in one of the tests (5) with $`1\le j\le M`$ and $`b>2D+a`$. Thus the remaining average tends to zero by (5), with a factor at most $`2\|f\|_\infty`$ for the two orders. Send $`M`$ to infinity. The bound $`L`$ allows summation with the weights $`\pi`$, proving the second line of (4).
