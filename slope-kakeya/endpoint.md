# Extracting a planar configuration at equality

[Main results and proof index](README.md)

We show that the three-frequency estimate of [the sharper slice argument](../slope-trim/sharpen.md) has a strict power saving even at shape exponent

```math
s=11/6.
```

In particular it holds whenever $`\|B\|\le X^{-11/6+o(1)}`$. Keep all other hypotheses of that argument. We use the notation and equation numbers from [slices](../slope-trim/slices.md).

## 1. Equality in the exponent comparisons

Suppose the count is at least $`NX^{3h+2u-o(1)}`$. Pass to limiting logarithmic exponents as there, and put

```math
\delta=e-\lambda,\qquad \sigma=e-h,\qquad v_0=u-\kappa.
```

The first comparison and the high-multiplicity comparison in [slices §7](../slope-trim/slices.md#7-the-incidence-bound) still have strict margins, since $`7-4s`$ and $`5-3s`$ are negative. In the middle comparison the excess of the first alternative over the target is at most

```math
10h+u-6s-3B_0-2\alpha-\delta, \tag{1}
```

retaining the losses from $`\alpha`$ and $`3e+\lambda=4e-\delta`$. The second alternative adds $`\sigma`$. Thus if $`\sigma<\delta`$ we are done. If $`\sigma=\delta=0`$ we are done as well, since equality in (1) would require $`h=u=1`$, $`B_0=0`$ and hence $`\sigma=1/6`$.

It remains to take

```math
\sigma>0,\qquad 0\le\delta\le\sigma,\qquad
B_0+\sigma\le1/6,\qquad h>s/2.
```

For projected rank one, [the common-direction argument](../slope-trim/sharpen.md#2-a-single-projected-direction) bounds the last term of (13) after summing the direction groups by the first alternative (1), with the additional loss

```math
4(v_0-l)-3(v_0-2l)_+\ge0
```

in the cubed comparison. Equality requires $`l=v_0`$. There are then only subpower many directions in these groups, and one may retain a single group with the full average exponent. Within it no nonparallel hyperplanes give the same line, by the injectivity required of $`R`$ on its plane.

For projected rank at least two, [the small-volume bound](../slope-trim/sharpen.md#3-small-projected-volume) still works through $`v_0=3/8`$ because

```math
3v_0+6h-4s\le-5/24.
```

Suppose $`v_0>3/8`$. In [the coincidence estimate](../slope-trim/sharpen.md#4-the-primitive-normal-of-a-coincidence) we improve the nonparallel contribution by at least $`\sigma-\delta+1/24`$. Indeed in that chapter use the division at $`|\omega|=X^{\sigma+1/20}`$ instead. The long primitive normals save $`\sigma+1/20`$. In the short range recovery of $`\omega`$ still works since

```math
q_i-[\gcd(n,Q_i)]\ge s-3h/2\ge1/3>\sigma+1/20.
```

Also $`q'_k\ge5/6`$. The short range saves at least

```math
\min(v_0,q'_k)-(2h-s)-\delta\ge\sigma-\delta+1/24
```

because $`2h-s\le1/6`$. The comparisons apply also when $`\delta=\sigma`$. Thus the second alternative after this change gives a strict saving. The first can remain only if (1) is zero.

In all cases the only remaining data have

```math
\begin{gathered}
u=h=1,\qquad B_0=\alpha=\delta=p=0,\qquad e=\lambda=7/6,\\
T=2,\quad Z=2+\kappa,\quad L_0=13/3+\kappa,\quad
P_0=8/3+2\kappa.
\end{gathered} \tag{2}
```

Here $`0\le\kappa\le1`$. For these data, hyperplanes identical in the whole shift space have combined multiplicity $`X^{o(1)}`$ by [slices §5](../slope-trim/slices.md#5-counting-the-hyperplanes). In the sum of squared line multiplicities (11) the nonparallel pairs have total at most

```math
S_0 X^{L_0-1/24+o(1)}. \tag{3}
```

In rank one this term is zero.

## 2. A single square

For every fixed $`\eta>0`$, line multiplicities at least $`X^\eta`$ can be discarded. Indeed, on such a line, pairs of identical original hyperplanes contribute only a vanishing proportion of the squared multiplicity since each original multiplicity is subpower. Thus (3) applies up to a constant to the entire squared-multiplicity sum over these lines. In the argument at [slices (12)–(13)](../slope-trim/slices.md#7-the-incidence-bound), the high-multiplicity range already has a strict saving. For the remaining dyadic groups the first two terms in (13) have strict savings and (3) saves $`1/72`$ in the last term. Letting $`\eta`$ decrease sufficiently slowly now leaves subpower multiplicities. Count each remaining line once per square.

Use the points of $`\mathcal W`$ in these squares and put $`n_b`$ equal to their number in square $`b`$. We have

```math
\sum_b n_b=|\mathcal W|\ge S_0 X^{P_0-o(1)},\qquad
\#\{b\}=O(S_0).
```

There are at most $`X^{L_0+o(1)}`$ lines per square by (9) of slices. The incidences now total at least $`X^{2-o(1)}\sum_b n_b`$. For fixed $`\eta>0`$ discard also the squares with $`n_b>X^{P_0+\eta}`$. Indeed the elementary incidence bound in such a square gives at most

```math
X^{o(1)}\big(1+X^{L_0-P_0-\eta}
  +X^{(2L_0-P_0-\eta)/3}\big)
```

incidences per point, with a strict saving since $`L_0-P_0\le5/3`$ and $`2L_0-P_0=6`$.

After another slowly decreasing $`\eta`$ the remaining squares still have at least $`S_0 X^{P_0+2-o(1)}`$ incidences in total. Choose one with at least $`X^{P_0+2-o(1)}`$ incidences and at most $`X^{P_0+o(1)}`$ points. In its integer coordinates the side has exponent $`s+\kappa=11/6+\kappa`$. Its lines have primitive direction lengths of exponent $`\lambda=7/6`$ by (7) of slices. At each direction their number has exponent at most $`\delta+Z=2+\kappa`$ by the bound for one projected direction after (9) there.

With $`r=X^{1/3+\kappa}`$ these are precisely the [planar incidence assumptions](adjacent.md). There are at most $`X^{2+o(1)}r^2`$ points, at most $`X^{4+o(1)}r`$ lines and at least $`X^{4-o(1)}r^2`$ incidences. The [global contradiction](global.md) proves the desired saving.
