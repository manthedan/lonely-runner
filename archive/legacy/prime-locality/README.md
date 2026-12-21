# Locality and conditional pairs under prime dilations

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We prove a conditional pair identity for point processes with the prime projection laws. After the real Kronecker factor is given, the presence and mark at any one candidate for a recurring point give no further information about the intensity of the remaining points. We also show that even a global rule using independent random variables attached at points can use them only at their individual positions, under translation and dilation symmetry and a variance bound.

## 1. The covering application

Use the [ordinary all-prime process](recurrent.md#1-ordinary-process) with stationary real times, Haar labels in $`\widehat{\mathbb Z}`$, arbitrary extra marks and product factorial pairs. In each real ergodic component, a nonzero real gap recurs when it is an atom of the displacement measure per unit time. Write $`Y`$ for the points having some recurring gap and $`Z`$ for the rest. Write $`\mathcal K`$ for the real Kronecker factor including the component itself.

**Theorem 1.** The following identity includes times, finite coordinates and marks.

```math
\mathbb E[Y\otimes Z\mid\mathcal K]
  =\mathbb E[Y\mid\mathcal K]\otimes\mathbb E[Z\mid\mathcal K].
```

The [earlier first moment theorem](../prime-peaks/README.md#2-results) gives countably many candidate times for $`Y`$ and constant conditional intensity for $`Z`$ in each component. The pair identity means we may additionally query any one candidate position, learning whether a point is there and, if so, its marks, without changing the conditional intensity of $`Z`$. The proof and a [necessary covering inequality](recurrent.md#4-a-necessary-covering-inequality) are in [Recurrent points](recurrent.md).

This identity concerns one query. The distinction matters even in finite experiments. With two independent fair bits $`A,B`$, set $`D=1_{\{A=B\}}`$. The mean of $`D`$ stays fixed after either separate query, but knowing both determines $`D`$. In this example $`A+B+D\ge1`$ always. It is only a probability example, with no spatial symmetry claimed. The general covering problem remains open.


## 2. The operator and its consequences

Use $`G=\mathbb R\times\mathbb A_f`$ with translations and simultaneous positive rational dilations. These actions preserve volume. All joint laws in the remaining results have both symmetries.

**Theorem 2.** Let $`W`$ have a measure preserving action of the dilation group. A bounded linear operator from $`L^2(G)`$ to $`L^2(G\times W)`$ intertwining translations on $`G`$ and the dilation actions is local if it satisfies the [measure bound (1)](multiplier.md#1-a-criterion). More precisely, it has the form

```math
(Tf)(y,w)=f(y)v(w).
```

The measure bound allows arbitrary locally finite invariant measures on displacements.

[The proof](multiplier.md) uses the scalar [invariant function lemma](../prime-entropy/white.md#1-invariant-functions) to obtain a vector statement. Inner products of two Fourier multiplier values are preserved when both real frequencies alone change by the same scale. First compare frequencies which differ at only finitely many places, then resample all coordinates. The same inner product calculation in the position variables gives [the single mark theorem](relative.md), which proves Theorem 1.

The other applications use a nonnegative output measure $`X`$ of finite intensity with

```math
\operatorname{Var}(X(f))\le C\|f\|_2^2.
```

This includes simple point processes with product factorial pairs.

* [Independent variables at points](marks.md) applies Theorem 2 to orthogonal increments from random priorities. Conditional on a background and independent random variables attached at its carrier points, the conditional mean measure of $`X`$ can depend on an attached variable only at the same point. This assumes finite mixed moments on compact sets.
* [Poisson input](poisson.md) allows an entire independent marked Poisson process in addition to the background. It can contribute to that conditional measure only at its own points, each using just its own mark and the background.
* [Several inputs](products.md) gives conditional orthogonality to counts from an independent background input away from coincident atoms. It also proves the vanishing of all bounded intertwining operators into two or more regular coordinates, without a measure bound.
* [Gaussian input](gaussian.md) uses this vanishing to show that independent Gaussian white noise supplies no conditional first moment information at all. In particular an equivariant factor of Gaussian and marked Poisson input alone giving a simple point process under the variance bound can only retain the Poisson positions with a fixed test of their individual marks.


## 3. Finite checks

Run [the diagnostics](check.py) with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The tests check 18,249 Gram entries and 1,947 vector averages, 13,824 priority projections and 768 locality assertions, 1,539 splitting and 1,377 insertion identities, 65,796 products of first digits and 73,920 denominator tests, 817 Hermite coefficients, and 31,823 finite covering laws of which 1,866 satisfy the specified conditional means. They illustrate the finite steps only. The adelic, operator and conditional measure arguments need independent review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
