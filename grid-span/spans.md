# Counting the portions between successive centers

[Main results and proof index](README.md)

## 1. The comparison

Take the decomposition $`V=S\sqcup W`$ in [the extraction](decomposition.md). At each center keep the least speed in $`V`$ having that center, and use only the centers won by $`W`$ for its intervals. Restrict to the remaining labels after the deletions of vanishing retained mass there, with the same election. In this chapter use $`W`$ for this remaining list and $`E_v`$ for the retained numerators modulo $`v`$. In particular

```math
\#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
  \quad\text{for every fixed }J. \tag{1}
```

The selected centers still give an almost cover together with $`S`$. Put

```math
F(t)=1_{\{\|vt\|>1/N\ \forall v\in S\}},\qquad B=1-F,\qquad
P_N=\int F\to P,\qquad q=1-P.
```

Write $`\ell_v=2/(Nv)`$ and use $`m_N=\sum_v|E_v|\ell_v\to m`$ for the retained mass in $`W`$. For each $`b\in[0,m]`$ choose a common length $`L\ge0`$ by continuity so that

```math
a_v=\min(\ell_v,L),\qquad
b_N=\sum_v|E_v|a_v\to b,\qquad
z_v=(\ell_v-a_v)/2.
```

For example use $`b_N=\min(b,m_N)`$.

**Proposition.** We have

```math
P\le (m-b)P+bq+b^2/2. \tag{2}
```

The distinction from [the small-boundary argument](../scale-mass/README.md#5-a-lower-bound-on-the-uncovered-portion) is that $`F`$ can vary arbitrarily often inside any of the intervals. We will charge the parts of intervals next to gaps using the location of their exposed ends.

## 2. Charging spans

Let $`1<T\le2`$. For $`1<s<T`$ take the selected intervals at $`W`$ with their lengths multiplied by $`s`$ and the same centers. Their union covers $`F`$ except on a set of measure $`o(1)`$ uniformly by monotonicity. Work with real lifts and suppose $`N>8`$. Remove every interval contained in another. For almost every $`s`$ the remaining left endpoints, centers and right endpoints occur in the same order. The only exceptional equalities of endpoints at distinct centers occur at finitely many values per period. The empty case already has $`P_N=o(1)`$.

Partition the circle by successive surviving centers $`c=n/v,c'=n'/w`$ in this order, measured on the lift at positive forward distance $`y`$. With one center per period use its next copy. The union on the span between them consists of the two adjacent halves up to overlap and truncation at the span ends. First charge the part where $`F=1`$ within $`s z_v`$ of the left end or $`s z_w`$ of the right end. Every half of a center contributes at most once. By [the outside first moment](../grid-remainder/moment.md) with the finite approximations of [the extraction](decomposition.md), the total charge is at most

```math
s(m_N-b_N) P_N+o(1). \tag{3}
```

Indeed on all retained intervals this charge is bounded by integrating $`F`$ times the count with scaled errors in $`[-sNv z_v,sNv z_v]`$. The count has uniformly bounded second moment, so approximation of $`F`$ in $`L^2`$ suffices. The estimate is uniform in $`s`$ since the error intervals are arbitrary within a fixed range.

If the surviving intervals overlap, charge the remaining part of the span by its full remaining length $`(y-s(z_v+z_w))_+`$. If they leave a gap, the remaining parts are next to the exposed ends

```math
e=c+s\ell_v/2,\qquad e'=c'-s\ell_w/2.
```

For instance the part by $`e`$ costs at most

```math
\int_0^{s a_v/2} F(e-h)\,dh. \tag{4}
```

Use the opposite sign for the other orientation.

We integrate all inequalities against $`ds/s^3`$ on $`[1,T]`$. The left side, measuring the part of $`F`$ covered by the expanded intervals, has limit $`P(1-T^{-2})/2`$. By (3) the near-center charge costs at most $`(m-b)P(1-1/T)`$ in upper limit.

## 3. The exposed ends

If an exposed end $`e`$ of a gap has $`F(e)=1`$, the point $`e`$ itself was missed at the original radius by both $`S`$ and the selected intervals of $`W`$. Indeed $`e`$ is a boundary point of their expanded union and $`s>1`$, so any original selected hit would put it in the interior. Write $`D`$ for this original missed set. We have $`|D|=o(1)`$.

Use $`s a_v/2`$ as an upper bound in (4) at these exceptional ends. The integral of this bound, summed over the indicated ends of one orientation, is at most

```math
\int 1_D(t)
\sum_{v,n}\mathbf1_{\{|N(vt-n)|\le T\}}\,dt=o(1), \tag{5}
```

where the sum uses all retained centers with their lifts. In fact for each center the change $`s\mapsto e`$ gives absolute Jacobian $`1/(Nv)`$ and the resulting weight $`Nv a_v/(2s^2)`$ is at most one. The second moment of the displayed count is bounded by [the distinct-center bound](../progressions/external.md#1-reducing-to-a-conditional-prime-step), giving (5) by Cauchy–Schwarz.

On the other exposed ends $`B(e)=1`$. Bound their cost by summing (4) times $`B(e)`$ over **all** retained centers, with the analogous sum on the other side. The upper limit of the resulting integrated cost for both sides is

```math
b(1-1/T)q \tag{6}
```

where we replace the integrand $`F(e-h)`$ in (4) by one. Changing variables as in (5) now gives a count against $`B`$, with weight $`Nv a_v/(2s^2)`$. The first moment applies by step approximation in $`s`$ and integration of the superlevel sets of the label weights $`Nv a_v/2`$. Its mean before the factor $`B`$, for one orientation, integrates to $`b_N(1-1/T)/2`$. This proves (6).

## 4. The overlapping spans

Here we use [marked pair correlation](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers), applicable by (1) with the actual election masks, which depend only on numerator gcds. For a fixed pair of labels put

```math
A=\max(\ell_v,\ell_w),\quad h=\min(\ell_v,\ell_w),
  \quad d=(A-h)/2,\quad f=(A+h)/2,\quad Z=z_v+z_w.
```

Noncontainment and overlap imply $`sd\le y\le sf`$. Bound the charge by summing over all ordered pairs of retained centers at positive forward distance, using the kernel

```math
K_{vw}(y)=\int_1^T(y-sZ)_+
  \mathbf1_{sd\le y\le sf}\frac{ds}{s^3}.
```

The marked correlation formula applies to this kernel divided by $`h`$ in the variable $`y/A`$. Its support is bounded, and its supremum and variation are bounded uniformly. For $`h\ge A/2`$ this follows directly at each $`s`$. For $`h<A/2`$ use

```math
K_{vw}(y)=\int_d^f (u-Z)_+
  \mathbf1_{u\le y\le Tu}\frac{du}{y}.
```

At fixed $`u`$ the integrand has bounded supremum and variation, and $`f-d=h`$.

The integral of this kernel on the positive axis is $`a_v a_w\log(T)/2`$. Indeed $`f-Z=(a_v+a_w)/2`$ and $`(d-Z)_+=|a_v-a_w|/2`$ by the common clipping rule. Thus integrating the positive part in $`y`$ at fixed $`s`$ gives $`s^2 a_v a_w/2`$. Since $`A h=4/(N^2vw)`$, the correlation formula now bounds the total integrated overlap charge by $`b_N^2\log(T)/2+o(1)`$.

Combining the charges gives

```math
\frac{P(1-T^{-2})}{2}\le
  (1-1/T)\big((m-b)P+bq\big)+b^2\log(T)/2.
```

Divide by $`1-1/T`$ and let $`T\downarrow1`$ to obtain the proposition.

For the elementary consequence, suppose $`P>0`$. Taking $`b=0`$ gives $`m\ge1`$. Write $`2\sigma=\lim M_V(S)`$, so $`\sigma\ge(1-P)/2`$ by [the extraction](decomposition.md#2-the-mass-of-the-grid-union). If $`P\le1/2`$ this gives $`\sigma+m/2\ge3/4`$. Otherwise put $`b=2P-1`$ in (2). Then

```math
\sigma+\frac m2\ \ge\
  \frac P2+\frac1{4P}\ \ge\ \frac1{\sqrt2}.
```

Choosing a nearby missed time in place of the original one gives the [stronger bound](anchor.md).
