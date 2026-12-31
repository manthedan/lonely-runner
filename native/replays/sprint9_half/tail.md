# 6. Tail estimates for the angular test

1. Assume throughout that $`f_1`$ vanishes in $`1/2<U<1`$. Take $`x\downarrow1/2`$ from above with $`1/2<z<1`$, using unit lifts and unit orders in [Rows §§11–12](rows.md). The only possible central denominator is one and only $`u=q`$ could matter for $`x`$ sufficiently close to half. Its limiting value is absent from this side. The prefix cannot contribute in the limit. Thus (10) of [Anchors](anchors.md) holds for each such $`z`$, now with $`|zU-r|<b/2`$. If all tail $`U\ge b`$, it holds also for every fixed lift and the unrestricted lift law. We continue to use $`J=r\alpha+m\gamma,\ U=r y+m/2,\ r\ne0`$. Positive contributions in distinct directions cannot coexist. Put $`F_b(U)=\int f_b(U,J)dJ`$.

## 6A. When a denominator has mass below $`U=b`$

2. For every $`D>0`$ we claim

```math
F_b(U)\ll_D T^{-D},\qquad T=\max(2,U,b), \tag{14}
```

almost everywhere at large $`T`$, uniformly in $`b`$. There is a fixed integer $`j_0\ge1`$ prime to a fixed $`B`$, an open bounded interval $`I`$ of $`y>0`$, and an open $`Z_0\Subset(1/2,1)`$ such that one fixed direction, $`m=0`$, fills the angular test whenever

```math
y\in I,\quad \alpha=j_0\beta,\quad \beta\text{ good},\quad
A\alpha\equiv-1\bmod B,\quad z\in Z_0. \tag{15}
```

Here $`A`$ ranges over units. With (8) take $`j_0=1,\ y`$ just above half and $`z`$ sufficiently close to one. All the $`r=j`$ qualify because $`j<B`$, and the sum is at least one. With (9) take $`j_0=j,\ y=jx`$ for the $`x`$ of that assertion, $`r=1`$ and $`z`$ sufficiently close to $`1/2`$ from above. Indeed $`B\ge2,\ B<j<2B`$ gives $`|zj x-1|<B/2`$ on such a rectangle. In both cases $`B`$ has positive profile mass and is available, and $`\beta`$ is taken unit at all primes of $`B`$. Windows outside the basic cell are legitimate by Rows §12 or the representative change in Anchors §5.

3. We show that a large-$`T`$ label can overlap (15) unless $`J`$ has exceptionally many small divisors. Assume $`J`$ prime to $`b`$. Choose a block of $`\gg T`$ consecutive positive integers $`r\asymp T`$, each permitting $`|zU-r|<b/2`$ on a nonempty open subinterval of $`Z_0`$. For example the union of the eligible intervals in $`r`$ has length $`|Z_0|U+b`$, and upper endpoint comparable to $`T`$. Take a fixed small fraction near that endpoint away from its edge. Choose $`r`$ in this block coprime to $`2b j_0 J`$ (the profinite condition means no common prime divisor). We justify the selection below.

4. Put $`d=(b,B),\ g=(J,j_0),\ a=r j_0/g,\ K=J/g`$. Then $`(a,K)=1`$. Choose $`m=g t\ne0`$ with

```math
y=(U-m/2)/r\in I,\quad d\mid t,\quad (t,aK)=1,\quad
2\mid t\text{ if }a,K\text{ are odd}.
```

Here $`d`$ is prime to $`aK`$, since it divides $`B,b`$, and $`(B,j_0)=1`$. The factor 2 if required is also prime to $`aK`$. The interval for $`t`$ has length $`\gg T`$ and endpoints $`O(T)`$. We justify the selection of both integers in the next paragraph.

5. Discard $`J`$ having more than $`(\log T)^2`$ prime factors through $`CT`$. This costs $`O_D(T^{-D})`$, since

```math
\mathbb E 2^{\#\{p\le CT:p\mid J\}}=\prod_{p\le CT}(1+1/p)\le O(T).
```

The total number of forbidden primes is now $`O((\log T)^2)`$ including the ordinary factor. Count after imposing the fixed multiple on $`t`$. Apply inclusion-exclusion to all forbidden primes, truncated at an odd integer $`k\asymp(\log\log T)^2`$, giving a lower bound by the alternating binomial sums. Their reciprocal sum is $`\le 2\log\log T+O(1)`$ by ordering as distinct integers, and the full product is $`\gg(\log T)^{-2}`$ by telescoping over the first $`O((\log T)^2)`$ integers. The discarded product terms cost $`o((\log T)^{-10})`$ by the exponential series, and the rounding errors are at most $`\exp(O((\log\log T)^3))=o(T^{1/2})`$. It gives both choices with constants depending on $`I,Z_0,j_0,B`$.

6. In the column $`r,m`$, the desired event $`\alpha=j_0\beta`$ requires $`K=a\beta+t\gamma`$. The Haar conditioning on divisibility by $`j_0`$ has positive density on the indicated $`J`$ by the congruence calculation of Anchors §7, since $`(a,t)=1`$. Conditional on this representation, goodness of $`\beta`$ has positive probability by that same paragraph. In more detail, one may start with additive $`\beta`$ instead of $`\alpha`$ on this cylinder, and $`a\beta+t\gamma`$ then has positive density at each $`K`$ prime to $`a`$. Multiplication by $`g`$ maps it to the required subset of $`J`$'s. The two demands $`AJ\equiv-r\bmod b`$, $`A\alpha\equiv-1\bmod B`$ are compatible modulo $`d`$ since $`m\equiv0\bmod d`$. Both demand unit residues, hence have positive unit probability together. Since $`m\ne0`$ this contradicts the distinct-direction exclusion for any positive mass of such $`U,J`$. There is no uniform lower bound needed. All choices of integer columns are countable, and $`y\mapsto U`$ has nonzero Jacobian. This proves (14).

## 6B. When every tail position has $`U\ge b`$

7. Here we only need the uniform estimate

```math
F_b(U)\ll_\epsilon U^{-2+\epsilon} \tag{16}
```

for large $`U`$. This part adapts the projection calculation in Angular §§2–3 (repository file archive/legacy/half-interval/angular.md) to rational labels. At $`A=0,z=1`$, Anchors §§5–6 give a unique nonincreasing slope on $`1/2<y<1`$. Its values are rational almost everywhere. Some primitive direction $`(p,h)`$, $`p>0`$, therefore fills an open interval $`I\Subset(1/2,1)`$ for a positive-measure set of $`\alpha,\gamma`$ (use rational subintervals of monotone level sets). On that ray the sum depends only on $`y`$ and $`K=p\alpha+h\gamma`$. Indeed the columns are $`(r,m)=l(p,h), l\ge1`$, and $`b\mid lp,\ (lK,b)=1`$ imply $`b\mid p`$. Thus it fills $`I`$ for a set $`E`$ of $`K`$ of positive probability, denoted $`e`$, under this projection. Shrink $`I`$ so $`p y+h/2-p`$ is bounded away from zero. Then only finitely many $`l,b`$ can contribute even for $`z`$ near one. Shrink further avoiding their finitely many eligibility boundaries. For some open interval of $`z<1`$ the same terms still qualify. They continue to qualify for **all $`A\equiv0\bmod p`$** and fill that rectangle. Choose $`Z_1`$ compact of positive length inside the angular interval so that $`z(p y+h/2)-p`$ stays away from zero there.

8. At a large fixed $`U`$ use $`r/U\in Z_1,\ p\mid r`$ and all $`m`$ with $`y=(U-m/2)/r\in I`$. These sets have cardinalities comparable to $`U`$, the latter sets being consecutive blocks, and $`0<|p m-h r|\ll U`$. For each $`J`$ prime to $`b`$ there is positive lift probability of both $`A\equiv0\bmod p`$ and $`AJ\equiv-r\bmod b`$. A positive angular interval around $`z=r/U`$ permits the hit. Thus by the distinct-direction test for almost every such $`U`$,

```math
\mathbb E_{\alpha,\gamma}
f_b(U,r\alpha+m\gamma)1_E(p\alpha+h\gamma)=0. \tag{17}
```

Positive probability of that lift and angle suffices, however small it may be.

9. For convenience here is the full estimate. Write $`T_U H`$ for the density in $`J=r\alpha+m\gamma`$ of the weight $`H(p\alpha+h\gamma)`$, averaging uniformly over the selected $`r`$, then uniformly over $`m`$. For $`H\in L^2(Z)`$,

```math
\|T_U H-\mathbb E H(p\alpha+h\gamma)\|_2
  \ll_\epsilon U^{-1+\epsilon}\|H\|_2. \tag{18}
```

Use characters on finite residue rings, indexed by $`\mathbb Q/\mathbb Z`$. Write $`c(t)=\mathbb E e^{2\pi i t\gamma}=\mu(B)/\varphi(B)`$ at order $`B`$ by inclusion-exclusion. For a finite Fourier polynomial the coefficient at nonzero $`t`$ is

```math
\mathbb E_r\sum_{p l=r t}\widehat H(l)\,\mathbb E_m c(h l-m t).
```

From here on $`B`$ denotes the order of $`t`$ in $`\mathbb Q/\mathbb Z`$ (the order $`B'`$ of $`hl-mt`$ is a multiple of $`B/(hr-pm,B)`$, since $`p(hl-mt)=(hr-pm)t`$, so $`|c(hl-mt)|\le1/\varphi(B')\le(hr-pm,B)/\varphi(B)`$). The inner mean has modulus $`O(\min(B\tau(B)/(U\varphi(B)),U/\varphi(B)))`$. Indeed complete periods give zero. Termwise the modulus is at most $`(h r-p m,B)/\varphi(B)`$ by multiplying the character by $`p`$, and over a period the sum of these gcds is at most $`pB\tau(B)`$ by expanding in divisors. Also the nonzero determinant is $`O(U)`$. Constants may depend on $`p,h,I,Z_1`$. By $`\sum_r(r,B)\ll U\tau(B)`$ and Cauchy-Schwarz, the squared coefficient is at most

```math
O_\epsilon(U^{-3+\epsilon})
\sum_r\sum_{p l=r t} |\widehat H(l)|^2/(r,B).
```

Here use the subpower bounds from Rows §8 and split at $`B=U^2`$. For fixed $`r,l`$, the sum of the reciprocal weights over $`t`$ is at most $`\tau(r)`$. Fixing $`g=(r,B)`$ fixes $`B=g\,{\mathrm{ord}}(pl)`$ and leaves at most $`g`$ solutions. Parseval gives (18), extended by density using bounded marginal densities for fixed $`U`$. With $`H=1_E`$, (17) gives $`e F_b(U)\ll_\epsilon U^{-1+\epsilon} F_b(U)^{1/2}`$, proving (16). No estimate on the number of denominators occurring was used.
