# No restriction on speed height for centered intervals

[Main results and proof index](README.md)

Here the speed list may have arbitrary height. The centers are the ordinary numerator grids with intervals allowed to move by a bounded multiple of their radii. We use the [gcd approximations](residues.md) and a different choice of step windows in [grid sampling](sampling.md).

## 1. Result

Keep at most $`N`$ **distinct** positive integer speeds $`v`$ and put

```math
Z(t)=\sum_v \sum_{j=0}^{v-1}
a_v(j)\mathbf1_{I_v}(t-j/v).
```

Here $`I_v\subseteq[-C/(Nv),C/(Nv)]`$ is an interval for fixed $`C`$, and $`a_v(j)`$ with $`|a_v|\le1`$ may be any function of at most a fixed number of quantities $`\gcd(j-c_{v,i},v)`$ with integer translates. Assume the count $`Z^+`$ with all marks replaced by their absolute values has bounded second moment. There is no bound on $`\max v`$.

**Theorem.** For fixed $`k`$ and pairwise nonparallel integral characters $`L_0,\ldots,L_k`$ on a torus of arbitrary dimension,

```math
\int\left(Z(L_0)-\int Z\right)
\prod_{i=1}^k B_i(L_i)=o(1) \tag{1}
```

uniformly for all measurable $`1`$-bounded $`B_i`$. The same holds with $`Z`$ replaced by its projection $`\mathcal P_s Z`$ for any positive integer $`s`$. One may translate the entire count by an arbitrary amount, or allow boundedly many such translates on separate sublists subject to the respective moment bounds. This follows by translating the torus variable for each summand before applying (1).

In particular the theorem applies to ordinary retained counts selecting the widest interval at each center. The selection is by a gcd mask and the second moment bound follows from the [weighted variance theorem](../fixed-height/scales.md). One can keep the same masks on any sublist and narrow or shift its intervals inside the original ones.

We prove [the sampling assertion for a count](mixing.md#1-sampling-the-count) for this setting, which suffices by §§2–3 there. For this purpose put $`V=\max(1,\max v)`$, using $`V=1`$ on the empty list, and choose

```math
P\ge (NV)^{100(d+2)}
```

where $`d`$ bounds the nilsequence degree. The estimate must hold uniformly in such $`P`$ and in the bounded-complexity nilsequence $`\Psi`$.

## 2. The step comparison

Fix a small $`\epsilon>0`$. Ignore intervals of length below $`\epsilon/(Nv)`$, at total mean cost $`O(\epsilon)`$. Over all rows errors of $`O(1/P)`$ per interval in mesh averages cost $`O(NV/P)=o(1)`$. We can also discard speeds $`v\le\sqrt N`$ throughout at cost $`O(N^{-1/2})`$.

For each remaining row write

```math
m_v=\lfloor P\inf I_v\rfloor,\qquad
L_v=\lfloor P|I_v|\rfloor,\qquad
W_v=\epsilon^2 P/(Nv^2).
```

Real lifts in this formula use the indicated short interval about zero. Discard the first and last numerator at cost $`O_C(N^{-1/2})`$ in all. Up to the endpoint errors stated above its weighted mean against $`\Psi`$ is obtained by multiplying

```math
\frac1v\sum_{j=1}^{v-2}\mathbb E_{z\in[L_v]}
a_v(j)\Psi(\lfloor jP/v\rfloor+m_v+z) \tag{2}
```

by $`v|I_v|\le2C/N`$. For any integer step $`w\in[P/v-W_v,P/v]`$ we may replace $`\lfloor jP/v\rfloor`$ by $`jw`$ in (2) at cost $`O((vW_v+1)/L_v)=O(\epsilon)`$ by overlap of the offset intervals. All resulting indices stay in $`[P]`$.

By [the gcd lemma](residues.md#2-testing-by-a-polynomial-orbit), after this replacement use $`a_{v,H}`$ in place of $`a_v`$ at cost at most $`2\epsilon`$ in (2) for $`H`$ sufficiently large and all sufficiently large $`N`$. Indeed at fixed $`w,z`$ the test in $`j`$ is an affine restriction of the given nilsequence with unchanged bounds, and restoring the omitted end indices temporarily costs $`O(1/v)`$. Write $`l_v=\gcd(v,L_H)`$ with $`L_H`$ as in that lemma. The new mask is periodic modulo $`l_v\le L_H`$ and has exactly the original mean.

In what follows all bounds are allowed to depend on $`\epsilon,C,H`$ and fixed complexity. Apply GT Theorem 1.19 as in [the original sampling proof](sampling.md#1-parameters), now with **fixed** $`M_0`$ large compared with $`\epsilon^{-1},L_H`$ and the initial rationality. Keep $`J=M^4`$, the same covers and tolerance $`\delta=M^{-E}`$, and use steps in

```math
\mathcal W_v=r\mathbb Z\cap[P/v-W_v,P/v].
```

Every step set has size $`(1+o(1))W_v/r`$. Here $`M`$ has an upper bound depending only on the fixed parameters. The polynomial exponents below will again be independent of $`A`$.

We need a good step for each speed, with a controlled collection of exceptions. Require that on each cover $`h`$ be $`\delta`$-equidistributed on every progression inside $`[P]`$ of step $`l_v w`$ and length at least $`v/(3Jl_v)`$. If this holds, the [comparison by blocks](sampling.md#5-comparison-of-averages) gives

```math
(2)=\left(\mathbb E_{j\bmod v}a_v(j)\right)
\mathbb E_{n\in[P]}\Psi(n)+O(\epsilon). \tag{3}
```

Indeed split $`j`$ into the same $`J`$ blocks and further into classes modulo $`l_v`$. Each intersection has the required length and the weight is constant. The rational factor depends only on $`m_v+z\bmod r`$ since $`r\mid w`$, independently of the numerator class. The freezing error is $`O(M(1/J+1/v+vW_v/P))`$. The errors from class lengths are $`O(Jl_v/v+r/L_v)`$, and the equidistribution error is at most $`M^{-3}`$. The comparison on all of $`[P]`$ uses step $`r`$ exactly as before.

## 3. Exceptional speeds

If a speed has no good step, [the progression test](sampling.md#2-failure-on-progressions) gives a nonzero horizontal character $`\eta`$ of modulus $`M^{O(1)}`$ in $`X'`$ witnessing the inequalities there for at least an $`M^{-O(1)}`$ fraction of $`w\in\mathcal W_v`$. We can multiply it by $`l_v^d`$ in making this deduction, so for $`\eta(h(n))=\sum_i\alpha_i n^i\bmod1`$ the bounds become

```math
\left\|w^j\sum_{i=j}^d\binom ij\alpha_i n_0^{i-j}\right\|
  \le M^{O(1)}v^{-j},\qquad 1\le j\le d. \tag{4}
```

Indeed the original step is $`l_vw`$, and multiplication of the $`j`$th estimate by $`l_v^{d-j}`$ costs a fixed power of $`M`$. The starting point may depend on the step and satisfies $`|n_0|\le P`$.

As in [the descending argument](sampling.md#3-descending-the-coefficients), treat all speeds witnessed by the same character together. Suppose higher coefficients have already been reduced to within $`M^{O(1)}P^{-i}`$ of integers by a common bounded multiplication of the character. Then $`\|\alpha_j w^j\|\le M^{O(1)}v^{-j}`$ on the witnessing steps for every remaining speed. If there is any such speed, take the **smallest** one $`v_0`$. Applying the same circle argument at $`v_0`$ gives

```math
b\alpha_j=a+\lambda/P^j,\qquad
1\le b\le M^{O(1)},\quad a\in\mathbb Z,\qquad
|\lambda|\le M^{O(1)}(N v_0^2)^j. \tag{5}
```

Here the length of the progression of steps is comparable with $`\epsilon^2 P/(rNv_0^2)`$. Take $`b,\lambda`$ fixed for this degree and character.

For each remaining $`v`$, the function $`f(y)=\lambda(y/P)^j`$ has values within $`\Delta=M^{O(1)}v^{-j}`$ of integers on the same fraction of the steps. Suppose $`\lambda\ne0`$ and let $`R_v`$ be its range length on $`[P/v-W_v,P/v]`$. The identical monotonicity estimate gives a witnessing fraction at most

```math
O\left(\Delta(1+1/R_v)+(1+R_v)r/W_v\right).
```

The last term is $`o(1)`$ by (5) and the size of $`P`$, uniformly in the heights. Also $`\Delta=o(1)`$ since $`v>\sqrt N`$. Thus $`R_v\le M^{O(1)}v^{-j}`$. The lower bound by the derivative is now

```math
R_v\gg_d \frac{|\lambda| W_v}{P v^{j-1}}
  =\frac{\epsilon^2|\lambda|}{Nv^{j+1}}
  \quad\text{up to a fixed factor}.
```

Comparing a witness with $`P/v`$ and using this lower bound gives

```math
|\lambda-u v^j|\le M^{O(1)},\qquad
|\lambda|\le M^{O(1)}Nv,\qquad u\in\mathbb Z. \tag{6}
```

This holds also for $`\lambda=0`$.

Set aside speeds with $`u\ne0`$. There are only $`M^{O(1)}`$ possible nonzero integers $`D=|uv^j|`$ in (6), independent of the size of $`V`$. For each such integer,

```math
v^j\mid D,\qquad D/v^j\ll M^{O(1)}N/v^{j-1}.
```

At $`j\ge2`$ there are $`O(M^{O(1)}\sqrt N)`$ possible speeds since each quotient determines $`v`$. These rows cost $`o(1)`$ by the first moment bound. At $`j=1`$ the exceptions lie in a bounded number of sets of the form

```math
v\mid D,\qquad 1\le D/v\le C_1 N \tag{7}
```

with fixed $`C_1`$, though $`D`$ may be arbitrarily large.

For every survivor $`u=0`$ in (6) and multiplying the character by $`b`$ gives the required reduction at degree $`j`$. Continuing down the coefficients would give a slow character on $`[P]`$, impossible for large enough $`A`$ as proved in [the sampling argument](sampling.md#2-failure-on-progressions). The order of choices is unchanged. First absorb $`L_H`$ and $`\epsilon^{-1}`$ in $`M_0`$, then fix the powers for the cover tests and the finitely many descents, and then $`A`$. The resulting upper bound for $`M`$ is fixed before letting $`N`$ tend to infinity.

## 4. Reciprocal divisors

For a fixed set (7) its total contribution has $`L^1`$ norm $`o(1)`$, uniformly in $`D`$. To prove this let $`\eta>0`$ be fixed. The speeds with $`D/v<\eta N`$ number at most $`\eta N`$ and contribute $`O_C(\eta)`$ in first moment. All other intervals lie within $`CC_1/D`$ of a point $`m/D`$ with numerator divisible by a divisor $`D/v`$ in $`[\eta N,C_1N]`$. The proportion of such residues $`m\bmod D`$ tends to zero by the [ordinary divisor-window estimate](../index-colors/divisors.md#ordinary-divisor-windows). In detail, the restricted divisibility event has period $`D`$, so its proportion is its natural density, bounded by the density for the unrestricted window. Thus the union of these intervals has measure $`o_\eta(1)`$, even when the neighborhoods overlap. The integral of $`Z^+`$ over it is $`o_\eta(1)`$ by Cauchy–Schwarz. Now let $`\eta\downarrow0`$.

The mesh first moment of these absolute counts differs from the integral by $`O(NV/P)`$ by counting endpoints. Hence (7) may be discarded also from the mesh against $`|\Psi|\le1`$. There are boundedly many such sets at fixed $`\epsilon`$. Summing (3) with factors $`v|I_v|`$ and then taking $`\epsilon\downarrow0`$ proves the sampling assertion. This completes the proof of (1).
