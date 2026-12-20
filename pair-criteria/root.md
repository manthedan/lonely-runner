# At the first point

[Results](README.md) · [Bounds on the kernel](kernel.md)

## 1. Translating an observation

Work with (1), $`B`$ having law $`P`$ on a standard Borel space $`\mathcal B`$. For the kernel proof suppose $`\alpha`$ has positive mass $`c`$. Use $`\pi=\alpha/c`$. Write $`w=(v,y)`$ for a position displacement and the second mark. Given an ordered pair $`(g,x),(g+v,y)`$, use the observation

```math
b=T_g B.
```

The joint measure of $`g,x,b,w`$ obtained by counting the pairs in expectation is

```math
dg\,\alpha(dx)\,P(db)\,\Gamma_{x,b}(dw). \tag{5}
```

Indeed translation invariance gives the Haar factor $`dg`$ by testing nonnegative functions of the other variables with $`w`$ in bounded position boxes. Absolute continuity in the root mark and observation on such tests follows by dropping the second point when checking null sets. The root count with $`b=T_g B`$ has mean $`dg\,\alpha(dx)\,P(db)`$ by (1) and stationarity. The measures in the argument are finite on bounded position boxes for both points by product pairs. These facts give (5) by disintegration. Evaluating at the random root uses the action on $`\mathcal B`$, with the group identities there. Equivariance of the observation on the original law is used only for fixed transformations.

With $`Q=\pi\otimes P`$ we have

```math
\begin{aligned}
  \int\Gamma_{x,b}(dw)\,P(db)&=\mu(dw)\quad\text{for almost every }x,\\
  \Gamma_{x,D_q b}&=(D_q)_*\Gamma_{x,b}\quad Q\text{-a.s.}
\end{aligned} \tag{6}
```

by product pairs and dilation invariance, since $`T_{qg}D_q=D_q T_g`$ and $`q`$ preserves Haar on $`G`$. All dilation identities use only countably many positive rationals.

Undoing the translation in (5), the conditional pair intensity given $`B=b_0`$ in position-displacement coordinates is

```math
dg\,\alpha(dx)\,\Gamma_{x,T_g b_0}(dw).
```

Thus it suffices to prove the density bound or equality for $`\Gamma_{x,b}`$ against $`\mu`$ for $`Q`$-almost every $`(x,b)`$. Take the Lebesgue decomposition on the joint measure $`Q(dx,db)\,\Gamma_{x,b}(dw)`$ against $`Q\otimes\mu`$. Disintegration gives measurable choices of the densities and singular parts, and a jointly measurable singular support with null sections for almost all parameters. The same is true after the translation by Fubini and invariance of $`P`$.

## 2. Averaging in the real direction

For $`v=(t,a)`$ and $`R>0`$ write $`R\cdot v=(Rt,a)`$, with the same notation on $`w`$ leaving the mark unchanged. For $`\psi\in L^1(\mu)`$ let $`\psi_R(w)=R^{-1}\psi(R^{-1}\cdot w)`$. We claim that

```math
\Gamma_{x,b}(\psi_R)\longrightarrow\mu(\psi)
  \quad\text{in }L^1(Q)
  \quad(R\to\infty). \tag{7}
```

Take first $`\psi=1_I1_V1_D`$ with $`I`$ a bounded interval, $`V`$ a coset of a compact open subgroup $`U\subset F`$ and $`D`$ a mark test. Use roots in $`[0,1]\times U`$ in (5). For each root the second point is required to have finite coordinate in $`V`$. Up to time strips of bounded lengths at the two endpoints the time requirement is $`RI`$. Reinstating the root costs at most one. Consequently $`c|U|`$ times the norm of the difference in (7) is bounded by

```math
\frac1R\mathbb E\left[
  X([0,1]\times U)
  \left(
  \big|X(RI\times V\times D)-R\mu(\psi)\big|
  +X(\text{endpoint strips}\times V)+1\right)\right].
```

Here an omitted mark test counts all marks. To obtain this bound, test against any function of $`x,b`$ of absolute value at most one, using the root first intensity for the constant term. The bound tends to zero by Cauchy–Schwarz and the product pair variance of box counts. Now use linear combinations and $`L^1`$ approximation, since (6) controls the error uniformly in $`R`$.
