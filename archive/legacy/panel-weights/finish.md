# Returning to the earlier agreements

[Main results and proof index](README.md)

## 1. Comparing the measures

Consider events of an initial pair of extensions surviving (16) which persist under translating all four hits together at fixed $`m`$. Suppose on the completed paths the event implies a test $`\mathcal E`$ of the output configuration. By the lower probability in [Restoring §3](release.md#3-the-corresponding-inputs), (18) at completion, and [Recovery §§2–4](recovery.md#2-counting-prime-choices), the original $`\Pi`$-mass of this event is

```math
\ll \mathcal L_2(\mathcal W1_{\mathcal E})
  +(\log U)^{-c_2}. \tag{23}
```

Indeed, multiply the initial mass by $`\tau^2/2`$ and first retain the paths passing both conditional counts throughout. Any losses remaining are among the first discards just estimated. At completion there are boundedly many choices per ordered pair of anchor centers, and the measure comparison follows by the sum in (4). More generally we can use a nonnegative function of the four translated hits bounded by $`M_0`$ on all paths and by an output test $`D`$ at completion, replacing $`1_{\mathcal E}`$ by $`D`$ and multiplying the last term by $`M_0`$. This follows from the same integration when the function is unchanged by the translations.

Take the whole event in (23). By (6) and (16) we have $`\int F^2\,d\mu\ll1`$. Multiply all weights at each state by $`1/\max(1,F)`$. This preserves a positive lower bound on $`\int F\,d\mu`$ by Cauchy using the old integral of $`F+F^2`$. All upper bounds continue to hold. Keeping the same notation after clipping gives

```math
F\le1,\qquad M=\Pi(1)=\int F^2\,d\mu\gg1
```

by bounded mass of $`\mu`$.

## 2. Counting agreements

Use $`h=h_0`$ and the block $`\mathcal A`$ of primes $`l`$ with $`h\le\log\log l<2h`$ from [Inputs §1](inputs.md#1-narrow-windows-and-cuts). We have

```math
|\mathcal A|\le \exp(e^{2h})=(\log U)^{o(1)}.
```

Thus the errors in (16) and (23) both tend to zero even multiplied by this cardinality.

Follow the [earlier comparison of Last Prime](../last-prime/finish.md). At $`l\in\mathcal A`$ keep temporarily only indices with $`l\nmid S`$ and $`v_l(z_i)=e_l`$. For their sum $`F_l`$ we have

```math
\int F_l^2\,d\mu=M-o(1)
```

uniformly. In fact $`l\mid S`$ costs $`O(1/l)`$ in the first moment by $`l\mid J`$ on the original input, with at most $`K`$ options for a third hit, and $`J`$ unchanged under the shifts. Use $`F\le1`$ for its second moment contribution. Any lower extension at a surviving pair forces irregularity at $`l`$ since it has level below both anchors. Two higher extensions also force irregularity using an anchor of level $`e_l`$. Such witnesses persist under all translations of the four hits, so these cases cost $`o(1)`$ by (16), (23), (6) and [Last Prime (9)](../last-prime/average.md#2-irregularity). This controls the higher part of the sum in squared norm, sufficient by Cauchy.

Use the same choice of anchor $`w`$ of level $`e_l`$ at all indices at this state and the color

```math
U_i^{-1}\left(
  \frac{n_{z_i}}{z_i/l^{e_l}}-
  \frac{n_w}{w/l^{e_l}}\right)\bmod l
```

on the weighted inputs. All multipliers are units at $`l`$. Equal colors give $`l\mid D'_{z_i z_j}`$ by scaling the displacements relative to $`w`$. Apply Cauchy at the state, splitting the weights into underlying branches if needed, to get at least $`(M-o(1))/l`$ matched mass before pair deletions. Thus for the measure $`\Pi_*`$ after (16), if $`D^+`$ counts primes of this block dividing $`D'_{z_i z_j}`$ but not $`S`$, then

```math
\int D^+\,d\Pi_*\ge (1-o(1))h M. \tag{24}
```

As in Last Prime the two input triangles share at least $`h-6h^{9/10}`$ common primes of this block, by the block tests and the support of both common sets in $`S`$. These all give agreement of the extensions at the output by expansion at the least anchor level, since a lower extension would have forced both anchor hits divisible on its input. Thus

```math
\omega_{\mathcal A}(D'_{z_i z_j})
  \ge h-6h^{9/10}+D^+.
```

This prime count is translation invariant. Its integral on the event of a count at least $`3h/2`$ is $`o(1)`$ by (23) with $`M_0=|\mathcal A|`$ and the exponentially decaying tail of the maximum count in [Last Prime (10)](../last-prime/average.md#3-prime-counts), using (6) and Cauchy. Elsewhere $`D^+\le h/2+6h^{9/10}`$. This contradicts (24) and proves Theorem 1.
