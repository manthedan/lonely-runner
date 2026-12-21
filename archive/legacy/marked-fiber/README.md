# Two sparse winning hits given arbitrary observations on one rational line

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We observe a return of a progression, including an arbitrary color of its horizontal index. The color may encode every selection decision on the rational line through that index. For sparse lists with shared centers in groups of bounded ratios, the ordered pair count of distinct winners has its ordinary mean even after conditioning on these data. The argument also requires a summability condition on the prime divisors common to the speed coefficients of the observed layer.

## 1. Statement

Take the sparse list $`W\subset[1,N^C]`$, $`|W|\le N`$, with the hypotheses of [conditional pair moments averaged over dilations](../dilation-groups/README.md#1-theorem). Thus $`C`$ is fixed, the additive energy is $`o(N^3)`$, and all but $`o(N^2)`$ pairs have

```math
\max(v,w)/\gcd(v,w)\ge N^{b_*-\eta_N}
```

with $`\eta_N\to0`$ and $`b_*=2.704189443\ldots`$ the [five-prime endpoint](../three-omissions/applications.md#1-at-the-endpoint). Elect the least speed in $`W`$ at each rational center. Write $`R_v(n)`$ for the indicator that $`v`$ wins at $`n/v`$ and $`\omega_v`$ for its mean over $`n\bmod v`$.

Use the following **condition on shared centers**. Partition $`W`$ into groups $`b_c A_c`$, where the $`b_c`$ are positive integers and the sets $`A_c`$ are subsets of one fixed finite set of positive integers. Require

```math
\frac1N\sum_{v\in W}\frac1v
\#\{0\le n<v:\text{ some }w<v\text{ in another group satisfies }v\mid nw\}
  \longrightarrow0.
```

One may also use the approximation version. For each $`\epsilon>0`$ a partition as above need only exist after deleting at most $`\epsilon N`$ speeds, with the fixed multiplier set allowed to depend on $`\epsilon`$, along a further subsequence of every subsequence. In that case the hypothesis on shared centers applies to the remaining list. The conclusion still uses the original election. In particular singleton groups work if the mean mass lost to earlier competitors tends to zero.

Take uniform time modulo $`N!`$. For arbitrary intervals $`I_v,J_v\subset[-K,K]`$ with $`K`$ fixed, possibly empty, write

```math
\begin{aligned}
  X_I(t)&=\sum_{v\in W}\sum_{n\in\mathbb Z} R_v(n)
    1_{\{N(vt-n)\in I_v\}},\\
  Y_{I,J}(t)&=X_I(t)X_J(t)-X_{I\cap J}(t),\qquad
    m_I=\lim_N\frac1N\sum_{v\in W}\omega_v |I_v|.
\end{aligned}
```

Here intersections are taken label by label. Use subsequences with convergent means. The count $`Y_{I,J}`$ records ordered pairs of distinct winning hits.

Take a finite family of the [noncomparable presentations and observations](../pair-sparse/README.md#1-statement), with polynomial bounds on all fixed windows. Denote the limiting observations by $`Z`$. Begin with linear lattices and all principal levels. For a chosen primary factor of horizontal dimension $`d\ge2`$ let $`s_N`$ be its integral row giving speeds $`v=s_N j`$ in the original horizontal indices $`j`$. Take a subsequence with profinite limit $`s`$ of this row and suppose

```math
\sum_{p:s=0\bmod p}\frac1p<\infty. \tag{1}
```

In particular this holds for primitive speed rows. A primitive column $`c`$ in this factor has original indices $`(j,n)`$ with $`\gcd(j_1,\ldots,j_d,n)=1`$. Reveal any mark $`r_N(j)`$ with values in a fixed compact metrizable space. It may be arbitrary apart from its dependence on the horizontal index alone.

**Theorem.** In every joint limit described above, with the chosen primitive column specified measurably by the ordinary observations,

```math
\mathbb E[Y_{I,J}\mid Z,c,r]=m_I m_J. \tag{2}
```

Equivalently one may use any fixed column choice in an integral frame chart and partition measurably over such choices. The assertion holds also for [affine layers and polynomial observations](extended.md), allowing horizontal dimension one. For a fixed layer $`k`$ the summability condition then concerns the primes dividing both the whole horizontal speed row and the constant term of that layer.

A countable family of tests on rational multiples of one line amounts to one mark using its primitive representative. The vertical integrality conditions are already in $`Z`$. One may also retain countably many ordinary and polynomial observations if every finite subcollection meets the hypotheses. Take conditional expectations first for finite collections and then increase them. In particular [the corresponding first moment](../pair-sparse/README.md#1-statement) gives

```math
\operatorname{Var}(X_I\mid Z,c,r)=m_I.
```

The first moment there allows two marked columns and needs neither the condition on shared centers nor (1). We make no covering assumption here.

## 2. Proof map

1. [The incidence action](incidence.md) recenters time by an integer determined to each required precision by the observed primitive column. Rational changes of time then preserve the horizontal index while scaling the real vertical error.
2. [The correlations of the other frame variables](hecke.md) decay by a power of the height of a rational time change, on bounded intervals of ratios. This step uses [Clozel, Oh and Ullmo, Theorem 1.1](https://ullmo.ihes.fr/publications/COU-Invent.pdf#page=3) for the linear group and character orthogonality on the remaining shear coordinates.
3. [The spectral calculation](spectrum.md) distinguishes sections independent of those frame variables. On these sections the observed phases at primes recover a simultaneous real dilation.
4. [The covariance operator](proof.md) incorporates the arbitrary weight on the marked column. Its equivariance and the spectral calculation force it to respect the simultaneous dilation. Shrinking the intervals in a product bound then proves (2).
5. [The extension](extended.md) treats offsets and polynomial data. One congruence at each denominator prime power suffices to control every transverse polynomial frequency.

## 3. Finite checks

Run the exact checks with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_fibers.py
python3 -IB check_transverse.py
```

[The incidence checks](check_fibers.py) cover 22,383 source and target fibers, 754,033 content tests, 1,036 row congruence bounds and 72,716 dual module containment tests. [The transverse checks](check_transverse.py) use 2,580 affine rows, 8,094 transverse congruence bounds and 2,394 scalar quotient bounds. The 799 monomial contractions cover all 431 transverse monomials in dimensions two through five and degrees one through five. The proofs of the limiting results are independent of the scripts.
