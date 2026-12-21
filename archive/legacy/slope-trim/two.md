# Two frequencies without a lower cutoff on the denominators

[Main results and proof index](README.md)

## 1. Notation and a short normal

Write $`s=2-\theta`$, $`0\le\theta\le1/6`$, and let $`\|B\|\le X^{-s+o(1)}`$. Use the notation of [the three-congruence lemma](../slope-shift/reduction.md#1-a-counting-statement), now with $`U=U_v=X^{u+o(1)}`$, $`0<u\le1`$, after [the local cuts](../slope-radial/local.md#2-divisors-near-this-length). In particular for each fixed $`A`$ the divisors of $`C_v`$ up to $`X^A`$ number $`X^{o(1)}`$, by local (3) with range a large fixed multiple of $`X`$. The [local proof](../slope-shift/inputs.md#1-preliminary-estimates) there works unchanged for $`\theta\le1/6`$ since $`s>3/2`$. We write $`[Z]`$ for a limiting exponent in base $`X`$, passing to subsequences and dyadic scales as necessary.

In the original dual basis write $`P`$ for the matrix of $`B^{-\top}`$, $`x_i`$ for the coordinates of a nonzero dual vector $`\xi_i`$ of length at most $`X^{o(1)}`$, and $`y`$ for those of $`\nu_v=a^\top/v`$. For two or three reduced fractions $`a_i/c_i`$ with $`1\le |a_i|,c_i\le H X^{o(1)}`$ put $`h=[H]\le u`$, $`m=\operatorname{lcm}_i c_i`$ and $`Q_i=m/\operatorname{lcm}_{l\ne i}c_l`$. Count

```math
g\sum_i(m/c_i)a_i x_i=Pj+r m y,\qquad 0\ne j\in\mathbb Z^d,
\tag{1}
```

for integers $`1\le g\le X^{o(1)}`$, $`|r|\le X^{o(1)}`$. In particular these include [the equations on restricted sublattices](../slope-shift/inputs.md#3-high-ratios) after multiplication by $`J_0`$. All coordinates of $`Pj`$ in (1) are polynomially bounded in $`X`$ since $`T_1\ll U`$, $`\|\nu_v\|\ll1`$ and the left side has polynomial size. The matrix $`P`$ itself need not be polynomially bounded.

We record two observations to use also with three slots.

* If $`Pj`$ and $`x_i`$ are not parallel, $`Q_i`$ has subpower many choices once $`j,x_i`$ are fixed. In fact $`Q_i`$ divides every component of $`Pj\wedge x_i`$ by (1), and some component is a nonzero integer of polynomial size.
* Suppose $`0<|j|\le X^{e+o(1)}`$ with $`0\le e<s`$ and $`Pj`$ is parallel to some $`x_i`$. Then there are at most $`X^{e+o(1)}`$ possible $`j`$, before choosing the fractions or vectors. Write $`j=t j_0`$ with $`j_0`$ primitive, $`t>0`$, and $`Pj_0=Lw`$ with $`w`$ primitive and $`L>0`$. The physical length of $`w`$ is at most $`X^{o(1)}`$, whereas $`|B^{-\top}j_0|\ge X^{s-o(1)}`$. Thus $`X^{s-o(1)}\le L\le X^{O(1)}`$. Also $`L\mid C_v`$ since $`C_v P^{-1}`$ is integral and $`j_0`$ is primitive. There are only $`X^{o(1)}`$ possibilities for $`L`$ by the local cut. For each $`L`$, $`Pj=0\bmod L`$ defines a subgroup with at most $`L`$ residues modulo $`L`$, by the cyclic cokernel of $`P`$. The [lattice count (1)](../slope-shift/higher.md#1-critical-input) gives the assertion, since for every possible rank $`k\ge1`$ the exponent is at most $`ke-(k-1)s\le e`$.

## 2. The square

With two slots assume both vectors are off the first axis. We claim the count at each label is at most

```math
H^2 U X^{-c+o(1)}
```

for some absolute $`c>0`$. Neither a content cutoff on the vectors nor a lower bound on $`c_i`$ is needed.

Put $`D=(c_1,c_2)`$, so $`c_i=D Q_i`$. Write $`\alpha=h-\max_i[Q_i]\ge0`$, whence $`[D]\le\alpha`$. In physical coordinates followed by multiplication by $`B^\top`$, (1) gives

```math
|j|\le X^{e+o(1)},\qquad e=2h-s-\alpha.
```

Indeed $`m/\min_i c_i=\max_i Q_i`$, and $`\min_i c_i\le HX^{o(1)}`$. Thus $`0\le e\le\theta`$ for nonempty groups, and $`h\ge s/2`$.

Suppose first that neither slot is parallel to $`Pj`$. Choose both vectors at cost exponent $`2u`$. Then $`j`$ belongs to $`P^{-1}\operatorname{span}(x_1,x_2,y)`$ of dimension at most three, costing at most $`3e`$ by projection to independent coordinates. Both $`Q_i`$ are recovered up to subpowers by §1 and $`D`$ costs at most $`\alpha`$. If the vectors are independent, both numerators are now determined. The excess exponent above $`2h+u`$ is at most

```math
u+3e+\alpha-2h\le 5-3s<0.
```

If dependent, the two vectors together cost only $`u`$, since the sum of the squares of the maximum multipliers $`K_w`$ of primitive off-axis directions is $`\le X^{u+o(1)}`$ by [the two-side box count](../slope-cubic/aliases.md#3-estimates-for-a-single-slot). The span for $`j`$ has dimension at most two. One numerator is free and determines the other, so the excess is at most

```math
2e+\alpha-h\le 3-2s<0.
```

Finally suppose $`Pj`$ is parallel to slot $`i`$. Choose $`j`$ at cost exponent $`e`$ by §1. This fixes the primitive direction $`w`$ up to sign. For given denominators and $`g,r`$, divide (1) by $`g`$ and reduce modulo $`Q_i`$ to prescribe $`a_i x_i`$ there. Writing $`x_i=l w`$, we have $`1\le |l|\le X^{u/2+o(1)}`$ since $`w`$ is off-axis and $`T_2\ll\sqrt U`$. Thus $`a_i l`$ lies in one residue class modulo $`Q_i`$ and has subpower many factorizations per value. The other product is then fixed and has subpower many factorizations too. Summing over $`Q_i\le H X^{o(1)}`$ costs at most

```math
X^{o(1)}\sum_{Q_i\le H X^{o(1)}}
(1+H X^{u/2}/Q_i)
  \le H X^{u/2+o(1)}.
```

The other private modulus and the common factor cost at most $`h+\alpha`$. This yields excess at most $`e+\alpha-u/2\le 3/2-s<0`$, completing the proof.
