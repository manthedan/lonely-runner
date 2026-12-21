# Representatives and determinant changes

[Result](README.md) · [Real factors](real.md)

## 1. Local coordinates

Use the [joint action](../joint-hulls/action.md#1-two-families-in-the-same-space). In rank $`r`$ representatives lie in

```math
SL_r(\mathbb R)\times GL_r(\mathbb A_f).
```

They are taken up to a rational left change $`C\in GL_r^+(\mathbb Q)`$, using $`C^\circ=(\det C)^{-1/r}C`$ at infinity. A representative integral invertible at all finite places exists by choosing a positive basis of the rational lattice defined by those local integrality conditions. Two such representatives differ by a left change in $`SL_r(\mathbb Z)`$. Lattices are read on rows. The determinant and the standard basis chosen in [the statement](README.md#1-setting) use these integral representatives.

For a multiplier $`d\in P`$ write $`g'`$ for transformed representatives. With suitable rational basis changes $`C_i`$ as above we have

```math
g'_{i,\infty}=C_i^\circ g_{i,\infty},\qquad
g'_{i,\ell}=C_i g_{i,\ell} A_{i,\ell}(d). \tag{3}
```

For a finite index,

```math
A_{i,\ell}(d)=\operatorname{diag}(\ell^{v_\ell(d)},1,\ldots,1),
  \qquad \det C_i=1/d,
```

where $`v_\ell`$ denotes valuation. This uses the independent physical units and hidden bases of [the extension](../joint-hulls/action.md#1-two-families-in-the-same-space).

For a real index, let $`F_{i,\ell,t}`$ be the [basis of the module](../real-hulls/modules.md#2-local-frames) $`tK_{i,\ell}(D_{1/t}\omega)`$ in the common rational identification. These choices agree for equal modules. Then

```math
A_{i,\ell}(d)=F_{i,\ell,1} F_{i,\ell,1/d}^{-1}.
```

This matrix is in the base $`\theta`$. It is the identity for primes $`d`$ outside the invariant finite user list $`J_\ell`$ for that place. All these base coordinates, with their whole histories, are unchanged under primes outside their respective finite lists.

Thus for either family $`C_i`$ belongs to $`GL_{r_i}(\mathbb Z_\ell)`$ whenever the prime $`d`$ is outside $`J_\ell\cup\{\ell\}`$.

## 2. A determinant test

Given a rational matrix of positive determinant, all its determinant valuations determine the determinant. Since the finite representatives in (3) are integral invertible, we have

```math
v_\ell(\det C_i)=-v_\ell(\det A_{i,\ell}(d)). \tag{4}
```

In particular each $`\det C_i`$ is a function of $`d,\theta`$. The finite determinant coordinates in the theorem therefore move by a unit multiplier $`(\det C_i)(\det A_{i,\ell}(d))`$ determined by these same data. This holds without the compensation at infinity as well, since the finite part of (3) is unchanged.

Take $`p\le P_0`$ prime with probability proportional to $`1/p`$. For $`d=1/p`$ one has, with probability tending to one,

```math
v_p(\det C_i)=1 \tag{5}
```

simultaneously in the tuple. This is immediate for finite factors and follows from [Real Flags, Theorem 1](../real-flags/README.md#1-real-frames) for real factors.

The fixed excluded primes have negligible probability. For real factors apply the cited result in the original law with the real selections. It passes to any fixed positive restriction on a compact interval of widths by domination, since the local index test is independent of the width and auxiliary frames.

## 3. Finite extra coordinates

We will verify item 3 of the theorem on every fixed finite set of places, using matrices and determinant values to arbitrary fixed finite precision. When a factor is removed in an induction on **conditional distributions**, retain its finite determinant values to that precision. By (4) they form a coordinate $`k`$ in a finite group with transformation

```math
k'=b_d(\theta) k. \tag{6}
```

The cocycle identity for $`b_d`$ is just composition, by (3)–(4). The action may change $`k`$ even at primes outside every prescribed finite list. We explain how to handle it separately from the admissible coordinates.

The same arguments allow any fixed finite group and a measurable cocycle over the original $`\theta`$ for this purpose. The product of the original law with independent uniform $`k`$ is invariant under the enlarged action. Every law obtained by attaching $`k`$ with arbitrary dependence to the original law is dominated by this product with constant the size of the finite group. This gives a reference measure when we need to integrate out auxiliary data.
