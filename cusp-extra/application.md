# A dual test for conditional pair counts

[Main results and proof index](README.md)

Use the setting and notation of [the sparse tail criterion](../cusp-pairs/README.md) without (T). At every positive integer $`T`$ let $`A^{(T)}`$ denote the winning sparse count with $`|N(vt-n)|\le T`$, using the same election. Take joint limits with all these counts, writing $`A=A^{(1)}`$ and $`m=\mathbb E A`$. At each fixed $`T`$ the pair law and uniform integrability give

```math
\mathbb E A^{(T)}=\operatorname{Var}(A^{(T)})=mT.
```

Fix any one observed linear lattice $`L`$ of horizontal dimension $`d\ge2`$, put $`D=d+1`$ and $`c=1/\zeta(D)`$. For a bounded Borel window $`U\subset\mathbb R^d\times(0,\infty)`$ let

```math
\mathcal B_T(U)=\{\text{some primitive }(\xi,\tau)\in L^*
\text{ has }(\xi,T\tau)\in U\}.
```

**Theorem.** There are an even nonnegative function $`g_L\in L^1(\mathbb R^D)`$ and a constant $`a_L\in[0,m]`$ with $`a_L+(c/2)\int g_L=m`$ such that

```math
\frac1T\mathbb E[(A^{(T)}-mT)^2\mid L]
  =a_L+\frac T2\sum_{(\xi,\tau)\in L^*_{\mathrm{prim}}}g_L(\xi,T\tau). \tag{1}
```

Consequently

```math
\lim_{T\to\infty}\frac1T\,
\mathbb E\left[(A^{(T)}-mT)^2 1_{\mathcal B_T(U)}\right]
  =c\int_U g_L. \tag{2}
```

The pair conclusion of the sparse tail criterion at **all** the stated levels, offsets and interval tests holds if and only if the limits in (2) vanish for every single linear factor and every bounded box $`U`$ in the upper half-space. It suffices to use an increasing sequence of boxes exhausting that half-space.

Here the events are explicit. For an observed basis $`B`$ and speed row $`a`$ as in the tail criterion, they use

```math
\xi=B^{-\top}j-k t a^\top,\qquad \tau=k/N,
  \qquad (j,k)\in\mathbb Z^d\times\mathbb Z
\text{ primitive}.
```

Thus $`k`$ is positive of order $`N/T`$ on each fixed box bounded away from $`\tau=0`$ in the scaled coordinates. The corresponding finite expectations for such a box have the stated limits in the order $`N\to\infty`$ and then $`T\to\infty`$, by Haar convergence, the null boundary under Siegel's formula and uniform integrability for each fixed $`T`$. The event has limiting probability $`c|U|/T+O_U(T^{-2})`$ by the independent second intensity.

## 1. Proof

Use the single-factor linear calculation in [the witness construction](../cusp-pairs/witness.md) and [the conditional formula](../cusp-pairs/finish.md#1-conditional-laws-of-the-pairs). Exhaust all compact error ranges in the same diagonal sequence. No tail hypothesis beyond uniform integrability at fixed radii was used in that formula. Write $`h\ge0`$ for the primitive density counting both signs when the two errors are tested by $`1_{[-1,1]}`$. By homogeneity the density for the test $`1_{[-T,T]}`$ is $`T h(x,z/T)`$. Its integral is $`T^2\int h`$. Hence

```math
\frac1T\mathbb E[(A^{(T)}-mT)^2\mid L]
  =m+\sum_{(x,z)\in L_{\mathrm{prim}}}h(x,z/T)-cT\int h.
```

First take rational $`T>0`$ including all positive integers, adding the rational radii to the diagonal. Put $`R=T^{1/D}`$ and form

```math
L'=R\,\operatorname{diag}(I_d,1/T)L.
```

This has Haar law and the right side is $`m+S_{L'}(h(\cdot/R))-cR^D\int h`$. In particular (1) of [the dual lemma](dual.md) holds. A countable unbounded sequence suffices for the lemma's proof. Alternatively, its inequality extends to every positive real $`R`$ by continuity in $`L^1`$ of dilation on the integrable input and Siegel's formula.

Apply the lemma with constant $`m`$. We have $`R(L')^*=\operatorname{diag}(I_d,T)L^*`$, giving (1) and (2).

If (2) vanishes for the stated boxes, then $`g_L=0`$ by nonnegativity and evenness. Thus $`h=0`$ by the dual lemma. Since the witness is a positive measure this rules out the linear witness altogether over bounded windows by exhaustion and homogeneity. The argument applies to every admissible pruning and diagonal choice. With the linear obstruction removed at every factor, the affine and product arguments in [the final chapter](../cusp-pairs/finish.md#3-homogeneity-eliminates-all-masses) apply unchanged. In the other direction, the full pair conclusion makes the conditional variance equal to $`mT`$ for each fixed $`T`$. The probabilities in (2) tend to zero, proving necessity.

## 2. Upper bound at a short primal vector

For every linear factor one has, unconditionally,

```math
\mathbb E[A^2 1_{\{\lambda_1(L)\le r\}}] \ll_d r^{d},
  \qquad 0<r\le1, \tag{3}
```

where $`\lambda_1`$ is shortest nonzero length. Indeed the lemma gives $`h(y)=\sum_{k\ge1}f(ky)`$ almost everywhere with $`\|f\|_\infty\ll_d m`$ and $`\|f\|_1\le\zeta(D)\int h\ll_d 1`$ by the witness mass bound. Thus

```math
\int_{|y|\le r}h(y)\,dy
  \ll_d r^D\|f\|_\infty \lfloor1/r\rfloor
  +\|f\|_1\sum_{k>1/r} k^{-D}\ll_d r^{D-1}.
```

Apply the primal conditional formula at $`T=1`$. The other terms in $`S_L(h)`$ in the presence of a short primitive vector cost $`O_d(r^D\|h\|_1)`$ in total by the independent second intensity, and the constant terms cost $`O_d(r^D)`$ by Siegel. This proves (3).

Consequently a failure of the full conditional conclusion forces at least one factor to attain this order, with lower bound $`\gg_L r^d`$ for every sufficiently small $`r`$, by the local variant of the tail criterion.

## 3. A condition involving only the sparse list

The pair conclusion also holds if

```math
\lim_{\epsilon\downarrow0}\liminf_{T\to\infty}
  \frac1T\,\mathbb E\left[(A^{(T)}-mT)^2
  1_{\{|A^{(T)}-mT|>\epsilon T\}}\right]=0. \tag{4}
```

Indeed on the complementary event the left side of (2) before the limit is bounded by $`\epsilon^2 T\Pr(\mathcal B_T(U))\ll_U\epsilon^2`$. Use (4) and existence of the limit. Uniform integrability of $`(A^{(T)}-mT)^2/T`$ is sufficient for (4).

Conversely, if the conditional formula fails, there exist a factor, a fixed box $`U`$ and a fixed $`\epsilon>0`$ such that the second moment in (4), still restricted to $`\mathcal B_T(U)`$ and before division by $`T`$, is $`\gg T`$ for all large integers $`T`$.
