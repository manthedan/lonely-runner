# From weighted records to simultaneous peaks

[Main results and proof index](README.md)

Use the [weighted triple setting](../small-dilates/README.md#1-statement) including small additive growth in each role. In particular $`H=N^\alpha`$, the lists $`X,Y,Z`$ have at most $`N`$ labels each and the total record weight is $`\gtrsim N^2`$. Put

```math
F_U(t)=N^{-1}\sum_{u\in U}e(ut),\qquad
e(t)=\exp(2\pi i t)\qquad(U=X,Y,Z).
```

**Bridge lemma.** On a subsequence there is a subpower factor $`D\ge1`$ depending only on $`N`$ such that the following holds. Let $`E(t)`$ count distinct triples $`(a_X,a_Y,a_Z)`$ of absolute values of the signed coefficient triples selected in §1 which are in the box

```math
H/D\le a_U\le D H,\qquad a_U\in\mathbb Z
```

with all pair gcds at most $`D`$ and

```math
|F_U(a_U t)|\ge 1/D
  \qquad (U=X,Y,Z).
```

Then

```math
\int_0^1 E(t)\,dt\gtrsim H/N. \tag{B1}
```

These selected coefficient triples have a parameter $`k\in[2,3]`$ and every signed triple selected carries weight $`\asymp_* N^2/H^k`$. If at time $`t`$ the number of multipliers in any one position passing its individual test is at most $`H^{1-\gamma+o(1)}`$, we have

```math
E(t)\lesssim H^{k-\gamma}. \tag{B2}
```

Indeed at each fixed pair in the complementary positions, a specified absolute coefficient in this position costs at most $`\lesssim1/H`$ by the opposite divisor bound. The full weight using the indicated multipliers is at most $`\lesssim N^2 H^{-\gamma}`$. Divide by the weight per signed triple.

## 1. Repeating a sum at fixed coefficients

After [coefficient groups §1](../small-dilates/groups.md#1-preparation) and before §2 there, impose the deletion in [Refinement §1](refinement.md#1-excluding-low-planes-before-the-bridge). This uses only the record hypotheses and the subpower coefficient pair gcds. Then use [coefficient groups §2](../small-dilates/groups.md#2-a-large-collection-of-coefficient-triples). On a subsequence this gives $`H^{k+o(1)}`$ different signed coefficient triples with $`2\le k\le3`$, all coefficient magnitudes $`\asymp_* H`$ and all pair gcds subpower. The dyadic selection makes the total weight at each of these triples $`\asymp_* N^2/H^k`$. Each triple $`a,b,c`$ has $`\gtrsim N^2/H^{k-1}`$ solutions among the three lists.

Write $`P=a\cdot X+b\cdot Y+c\cdot Z`$ with dots for dilation. For every fixed integer $`J\ge1`$, writing $`JP`$ for repeated addition,

```math
|J P|\lesssim NH^{k-1}.
```

Indeed, fix one presentation of each element of $`JP`$ in the form $`a x'+b y'+c z'`$ with $`x'\in JX`$, $`y'\in JY`$, $`z'\in JZ`$. For each such element and each solution $`a x+b y+c z=0`$ the tuple

```math
(x+x',y+y',z+z')\in (J+1)X\times(J+1)Y\times(J+1)Z
```

recovers the element by applying the linear form. Its fixed presentation then recovers the solution. This gives the bound since the product has size $`\lesssim N^3`$ by Plünnecke. We can use the original lists in $`P`$ even if the records have been restricted.

## 2. Large peaks on every factor

By Fourier orthogonality and Cauchy's inequality on the support $`JP`$,

```math
\int_0^1 |F_X(at)F_Y(bt)F_Z(ct)|^{2J}\,dt
  \ge \frac{(|X||Y||Z|/N^3)^{2J}}{|J P|}
\gtrsim \frac{1}{NH^{k-1}}.
```

For any fixed $`\epsilon>0`$ choose a fixed $`J`$ with $`2\epsilon(J-1)>2\alpha`$. On the set where any one factor has magnitude below $`N^{-\epsilon}`$, the contribution is at most

```math
N^{-2\epsilon(J-1)}\int_0^1 |F_X(at)|^2\,dt
  \le N^{-1-2\epsilon(J-1)}
```

since all factors have magnitude at most one and $`a\ne0`$. Therefore the set of simultaneous peaks with threshold $`N^{-\epsilon}`$ has measure $`\gtrsim 1/(NH^{k-1})`$, uniformly for all chosen coefficient triples.

Sum over the triples. Passing to absolute values of the coefficients does not change the peak sets and costs a factor at most eight in multiplicity. We obtain (B1) by taking $`\epsilon\to0`$ sufficiently slowly and including $`N^\epsilon`$ and the uniform factors in the coefficient and gcd bounds in $`D`$.
