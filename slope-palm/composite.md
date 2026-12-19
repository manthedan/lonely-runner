# Anchors at composite speeds

[Main results and proof index](README.md)

We extend [the prime-speed argument](anchor.md) to positive labels satisfying two tightness conditions. The observed row may have arbitrarily large common factors with a typical label.

## 1. Reducing the gcd ranges

Keep the scale $`M`$, the linear presentation $`a,B`$, and the sparsity and aspect assumptions of [the prime case](anchor.md). Take any list $`W`$ on this scale. For each $`v`$ let $`m_v`$ be uniform modulo $`v`$. Assume

```math
\begin{aligned}
  \lim_{T\to\infty}\limsup_N \frac1N\sum_{v\in W}
  \Pr((v,m_v)>T)&=0,\\
  \lim_{T\to\infty}\limsup_N \frac1{N^2}
  \#\{v,w\in W:(v,w)>T\}&=0.
\end{aligned} \tag{1}
```

The second condition implies [the reduced height condition](../cusp-pairs/lift.md#1-setting) as $`M/N\to\infty`$.

Use $`q,s,s',m,n_w,d_0,D_0`$ and the enlarged pair region (1) of [the prime case](anchor.md#1-the-centered-lattice). Allow raw pairs with no election at this step. We will compute the signed sum there for fixed values of

```math
J=(m,v),\qquad V=v/J,\qquad g=(w,V).
```

Here $`J,g`$ are the two prescribed integers and $`V`$ varies with the first label. Omitting the pairs with $`J>T`$ or $`g>T`$ costs a vanishing quantity as $`T\to\infty`$ in the upper limit of $`q^2`$ times their mass. For the second event this follows by the elementary distinct-center bound and (1). For the first use [the correlation of gcd marks](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) on $`|s|,|s'|\le K`$ with the indicator of $`(m,v)>T`$ and the unrestricted mark at $`w`$. At each fixed $`q`$ the main term, after multiplying by $`q^2`$, is at most

```math
4K^2\,\frac1N\sum_{v\in W}\Pr((v,m_v)>T).
```

The error vanishes as $`N\to\infty`$ at fixed $`q`$, hence also in the stated block order. This applies unchanged to an exceptional numerator gcd at the second label.

## 2. The lift of a congruence

Fix $`J,g`$ and take only anchors with $`Jg\mid v`$. Put

```math
A=V/g,\qquad w=g w_1,\qquad b=aB,\qquad
\gamma=\gcd(V,b_1,\ldots,b_d),\qquad C_0=V/\gamma,\qquad
R=V/N.
```

Thus $`w_1`$ is a unit modulo $`A`$. We also use

```math
\Lambda=\{B j:b j\equiv0\bmod V\},\qquad
\det\Lambda=C_0/N=R/\gamma.
```

As in [the prime case](anchor.md#1-the-centered-lattice), all but $`o(N)`$ anchors have shortest length of $`\Lambda`$ tending uniformly to infinity. Indeed a bounded vector gives $`J b j=i v`$ with $`i`$ a bounded nonzero integer. The progression argument there allows the fixed multiplier $`J`$. The discarded anchors cost $`o(1)`$ in weighted pair mass. In particular $`R/\gamma\to\infty`$ on the retained anchors.

Use the functions in (2) of [the ratio estimate](ratio.md), taking the lattice $`\Lambda`$ and reading $`b j/\gamma`$ modulo $`C_0`$ as the character coordinate. Denote the resulting function by $`f`$ and use the signed sum $`S_v`$ of [the prime case](anchor.md#2-a-signed-sum) at $`t_0=m/v`$. The translation direction may depend on $`J`$. The lower bound for $`S_v`$ is unchanged.

Write $`m=Jm_1`$. The determinant $`d_0`$ in the enlarged region has the form $`Jg d'`$ with

```math
1\le |d'|\le D_0/(Jg),\qquad
m_1 w_1\equiv d'\bmod A,\qquad (m_1,V)=1.
```

Thus $`(d',A)=1`$. The allowed residues $`m_1\bmod V`$ are equivalently specified by their inverses $`r=m_1^{-1}\bmod V`$, which run through the unit lifts of $`r\equiv w_1/d'\bmod A`$. At such a lift the vertical coordinate of a structural point at $`t_0`$ is

```math
qN(m_1 b j+V n)/V=qN\gamma u/V.
```

The corresponding horizontal condition is $`b j/\gamma\equiv u r\bmod C_0`$. The zero vertical coordinate contributes nothing for large $`N`$ at fixed translation distance, by the shortest length condition. Consequently

```math
S_v=\sum_{1\le|u|\le A_0 R/(q\gamma)}
\psi(q\gamma u/R) f(u r). \tag{2}
```

## 3. Averaging the lifted sum

For each retained anchor form the function

```math
\mathcal A(w_1)=\frac1R
\sum_{\substack{1\le |d'|\le D_0/(Jg)\\(d',A)=1}}\
\sum_{1\le |u|\le A_0 R/(q\gamma)}
\psi(q\gamma u/R)
\sum_{\substack{r\bmod V,\ (r,V)=1\\ r d'\equiv w_1\bmod A}}
f(u r).
```

We prove

```math
\frac1N\sum_{\substack{w\in W\\(w,V)=g}}
|\mathcal A(w/g)|=o(1) \tag{3}
```

uniformly on those anchors for fixed parameters, including $`q`$.

Use the Fourier expansion from [the ratio estimate, §1](ratio.md#1-fourier-expansion) with prefactor $`\gamma/R`$. Write $`e(x)=\exp(2\pi i x)`$ and write $`\chi_\xi(c)=e(\eta_\xi c/C_0)`$ for the character indexed by $`\xi\in\Lambda^*`$. The box at frequency scale $`Z`$ now has volume comparable to $`(R/\gamma)Z^d`$. Truncating at $`R^{\epsilon/2}`$ gives uniform error $`O(R^{-3})`$ in $`f`$ by rapid decay. There are at most $`g`$ lifts per term and $`O(R^2)`$ pairs of summation indices, so the resulting normalized error is negligible.

For unit $`w_1\bmod A`$, the condition $`(r,V)=1`$ is automatic at primes of $`A`$. Expand the rest by inclusion-exclusion over squarefree $`\ell\mid g`$ with $`(\ell,A)=1`$. Each term imposes $`\ell\mid r`$. Equivalently

```math
r=\ell t,\qquad
t\bmod V/\ell,\qquad
t\equiv w_1/(\ell d')\bmod A.
```

There are $`g/\ell`$ lifts. The sum of $`\chi_\xi(u r)`$ over them vanishes unless

```math
g\mid \ell\gamma\eta_\xi u.
```

In that case it is $`g/\ell`$ times the additive character of $`w_1\bmod A`$ of index

```math
\frac{\ell\gamma\eta_\xi u}{g}\,
\overline{\ell d'}\pmod A. \tag{4}
```

Use this expression on all $`w_1\bmod A`$ for the moment bound. It agrees with the required lift sum after inclusion-exclusion on the units.

Fix $`\ell`$, a dyadic frequency scale $`Z`$ and a dyadic height $`h`$ of the reduced ratios $`a_i/c_i=u_i/d_i'`$ in [the fourth moment](fourth.md). In the fourth power averaged over $`w_1\bmod A`$ only signed zero sums of the indices (4) contribute. Multiplying that congruence by $`g`$ first gives a zero sum of $`\gamma\eta_{\xi_i}u_i/d_i'`$ modulo $`A`$. All the $`d_i'`$ are units there, so one can reduce the fractions. After clearing the $`c_i`$, multiply by $`g`$ once more to obtain a congruence modulo $`V=gA`$, and cancel $`\gamma`$. This gives

```math
g\sum_i \pm a_i\Big(\prod_{j\ne i}c_j\Big)\xi_i
\in B^{-\top}\mathbb Z^d.
```

Since $`g`$ is fixed and $`h\ll R`$, the aspect assumption again forces exact vanishing. This argument only uses the character sum as a necessary condition. It does not require the index in (4) to have the same value at every repetition of a reduced ratio.

A fixed reduced ratio $`a/c`$ in the band occurs at most

```math
O\left(\frac R h
  \min(1,h/(\gamma |a|))\right)
```

times, using separately $`|u|\ll R/\gamma`$ and $`|d'|\ll R`$. The frequency coordinates lie off the first axis, and increasing the fixed box constant ensures volume at least $`h/\gamma`$. Apply [the weighted fourth moment](unequal.md) to bound the contribution $`\mathcal A_{Z,h,\ell}`$ by

```math
\begin{aligned}
  \frac1A\sum_{w_1\bmod A}|\mathcal A_{Z,h,\ell}(w_1)|^4
  &\ll_{B_0} Z^{-4B_0}
    \left(\frac{\gamma}{R^2}\frac R h\right)^4
    \left(\frac R\gamma Z^d\right)^3\frac{h^{4-\zeta}}\gamma\\
  &\ll_{B_0} R^{-1} Z^{3d-4B_0}h^{-\zeta}.
\end{aligned} \tag{5}
```

In (5) the subscript $`B_0`$ denotes any fixed decay exponent. Each residue has a bounded number of representatives among the $`w_1`$ in (3). As $`A/N\ll R`$, Hölder gives a summable bound on the dyadic tail in $`h`$ after summing over $`Z`$ and $`\ell`$.

For fixed $`h`$ pass to subsequences. If $`\gamma\to\infty`$, the proof of [the weighted fourth moment, §3](unequal.md#3-completion) gives the stronger bound $`O_h(1/\gamma^2)`$ times the cube of the box volume, so the right side of (5) gains $`O_h(1/\gamma)`$. If $`\gamma`$ stays bounded, use the original sum in this band. A nonzero contribution requires some bounded $`Bj`$ with $`b j\equiv\gamma u r\bmod V`$, whence

```math
c\, b j\equiv\gamma a w_1\bmod A
```

by cancellation modulo $`A`$. Unfold this congruence, using $`A\asymp v`$ and the bounded coefficients, to get

```math
\gamma a\,w=g c\,b j+iV
```

for bounded integral $`i`$. The progression argument of [the fixed heights estimate](ratio.md#3-fixed-heights) applies to $`w`$ with these bounded divisors as well, giving $`o(N)`$ labels. Each band is bounded pointwise by the repetition bound and the shortest length condition. This proves (3).

The time length for each lift at a fixed displacement is $`2/(qNv)`$ as in the prime case. Thus (3) gives

```math
q^2\mathbb E\sum^{\mathrm{enlarged}}_{v,w:\ J,g\ {\mathrm{fixed}}}S_v=o(1)
\tag{6}
```

on the retained anchors. Indeed the sum at each anchor before applying the time length is $`o(NR)`$ and $`R=v/(JN)`$.

## 4. Removing the translation

Fix the enlarged bound $`K`$ on the two errors. The exceptional pairs are those at which a negative translated summand can occur, as in [the prime case, §4](anchor.md#4-removing-the-translated-term). We need their upper limiting weighted mass to vanish as the translation distance grows. First impose a fixed cutoff $`T'`$ on the numerator gcd at the **second** speed, at a cost tending to zero with $`T'`$ by §1. No such cutoff is used in (6).

At a fixed center of reduced denominator $`b'`$ there are at most $`J`$ choices of a first label with numerator gcd at most $`J`$, since each speed is $`j b'`$ with $`1\le j\le J`$. The same bound holds with $`T'`$ for the second label. On replacing the two by the winners in $`W`$ itself the absolute errors can only decrease. Thus raw pairs under the cutoffs are dominated, for any event in the lattice alone, by $`JT'`$ times the full pair count in $`W`$ with its own election at radius $`K`$. The multiple-line and large-horizontal-coordinate bounds from [the witness construction](../cusp-pairs/witness.md#2-construction-and-absolute-continuity) apply under this domination. They need only the cap and prime-averaged tail for the unrestricted pair count from [the lift](../cusp-pairs/lift.md#2-a-narrow-count-tail), with no restriction by the common-prime classes. In passing from the translated lattice at the first center to the ordinary window, the shear (2) of [the prime case](anchor.md#1-the-centered-lattice) has bounded norm and leaves horizontal coordinates unchanged.

The small vertical coordinate estimate at the first center also transfers. The identity $`s/v=qN(t-t_0)`$ is unchanged under replacing the first hit by its winner at $`t_0`$, using the same nearby lift of the center. The winning speed is still in $`[M/C,CM]`$. Hence [the cap and first-moment estimate](anchor.md#3-concentration-on-a-single-line) applies with first error range $`[-K,K]`$. It gives a vanishing upper bound as the vertical tolerance decreases, for each fixed horizontal cutoff.

We can therefore repeat the two cases of [the translated-term argument](anchor.md#4-removing-the-translated-term), first at fixed $`J,g,T'`$ and then with $`T'\to\infty`$. These bounds are uniform in the translation direction, since the two cases use only the length of the translation. This proves the required vanishing exceptional mass. By the pointwise lower bound on $`S_v`$ and (6) we exclude every bounded linear witness with both errors at most one at fixed $`J,g`$. Exhausting those two indices by (1) proves the same exclusion for all the original winning pairs, including with a containing election.
