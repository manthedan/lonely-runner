# Counting distinct prime choices

[Main results and proof index](README.md)

[One-role Fourier estimate](role.md) · [Prime window](../prime-window/README.md)

Suppose $`P\to\infty`$, $`P^{3-\Delta}\le N\le P^4`$, $`V\subset[1,NP]`$ consists of at most $`N`$ distinct positive integers and $`E(V)\le N^3P^{-\kappa}`$, $`0<\kappa<.01`$. Fix $`R>0`$. Take weights $`f_i:V\to[0,1]`$ and intervals $`I_i(v)\subset[-R,R]`$, for $`1\le i\le3`$. At uniform time $`t`$ we count triples of hits $`(v_i,m_i)`$ with pairwise distinct centers and

```math
N(v_i t-m_i)\in I_i(v_i),
```

using weight $`\prod_i f_i(v_i)`$. Write

```math
M_i=\frac1N\sum_{v\in V} f_i(v)|I_i(v)|.
```

All pair tests use the original set $`V`$, before applying these weights or intervals.

## 1. The prime selection

Write $`L_P,Z_P`$ as in [Cap](../prime-window/cap.md), so every integer through $`P^{O(1)}`$ has $`O(L_P)`$ divisors, $`\log Z_P=o(\log P)`$ and $`L_P^C=o(Z_P)`$ for every fixed $`C`$. Put $`\mu_d=N^{-1}\#(V\cap d\mathbb Z)`$. Drop speeds up to $`N`$ and use the original dyadic endpoints $`B_v`$ of Cap §2, so $`NB_v/2<v\le NB_v`$.

Require at every pair $`v,w`$ that $`e=(v,w)`$ satisfy

```math
\mu_e\ge1/Z_P,\quad
\max(B_v,B_w)/e>P^{\kappa/8},\quad
\min(B_v,B_w)/e\ge P^{-\kappa/20000}. \tag{1}
```

These restrictions omit $`o(N^2)`$ ordered label pairs, by [Cap §§1–2](../prime-window/cap.md#1-winners). Indeed the count at the final restriction is $`O(N^2 L_P P^{-\kappa/20000})`$. There are $`O(L_P Z_P)`$ options for each surviving $`e`$ by $`\sum_d\mu_d\ll L_P`$.

Choose $`0<a<b`$ with $`b`$ sufficiently small given $`\kappa`$. Let $`\mathcal D`$ consist of the primes in $`[P^a,P^b]`$ with $`\mu_\pi<\pi^{-1/2}`$. The omitted primes in each dyadic interval $`[D,2D]`$ in this range number $`O(D^{1/2} L_P)`$, so the prime reciprocal theorem gives

```math
L=\sum_{\pi\in\mathcal D}\frac1\pi
  =\log(b/a)+o(1).
```

No prime of $`\mathcal D`$ divides a surviving $`e`$. At the pair of hits put

```math
d=\frac{|v m_w-w m_v|}{e}.
```

For a triple write $`d_i`$ for this integer at the pair opposite position $`i`$, using the order of the original three roles.

Let $`\mathcal J`$ denote integration over time and summation over the above weighted triples satisfying (1) at every pair. For $`1\le b_i\le9`$, write $`T(b_1,b_2,b_3)`$ for the number of assignments of **mutually distinct** primes of $`\mathcal D`$ to $`B=b_1+b_2+b_3`$ ordered slots arranged in three groups. In group $`i`$ each assigned prime must divide $`d_i`$.

**Claim.** For sufficiently small $`\Delta>0`$ given $`\kappa,a,b`$ we have

```math
\mathcal J T(b_1,b_2,b_3)
  = L^B M_1M_2M_3+o(1). \tag{2}
```

All estimates are uniform in the intervals and weights for fixed $`R,\kappa,a,b,\Delta`$.

## 2. Disjoint prime lists

We first prove the statement with each of the $`B`$ slots assigned its own list, pairwise disjoint, formed by imposing a single residue class modulo a modulus of size at most $`(\log P)^4`$ on $`\mathcal D`$. In this variant replace $`L^B`$ by the product of the reciprocal sums. We initially use fixed nonnegative compactly supported smooth functions of $`N(v_i t-m_i)`$ in place of the interval indicators, substituting their integrals in $`M_i`$. For these smooth tests the error relative to the exact label-restricted main sum will be smaller than every fixed inverse power of $`\log P`$.

Use [Transfer §§2–5](../prime-window/transfer.md#2-the-modified-scales) with **no** numerator masks. We give the precise substitutions. Split into dyadic ranges, ordered with endpoints $`B_1\ge B_2\ge B_3`$ and any fixed tie convention, keeping the assigned weights and tests on reordering. Prescribe the three frequent pair gcds exactly, using the independent bit construction of Transfer §3 at the pairs. They determine

```math
g=(v_1,v_2,v_3),\qquad H=B_1/g,\qquad h_i=B_i/g,
  \quad w_i=v_i/g.
```

Use labels $`w_i`$ with $`\mu=\mu_g\ge1/Z_P`$. The energy bound holds in each role, and the three supports are separated at every prime. Indeed if a prime divides some label in each support, the chosen tuple has gcd strictly larger than $`g`$. A primitive tuple has integral determinant coordinates $`A_i=(\mathbf w\times\mathbf m)_i`$ and

```math
|A_i|=(v_j,v_k)d_i/g.
```

Consequently every slot test is unchanged on replacing $`d_i`$ by $`A_i`$.

By (1), $`H>P^{\kappa/8}`$, $`h_i\ge P^{-\kappa/20000}`$ and $`h_i\ge H/P`$. For [the one-role estimate](role.md) take

```math
P_0=\min(P,HP^{\kappa/10000}).
```

Then $`P_0^{.99}\le H\le P_0`$, $`H/P_0\le h_i\le H`$, $`\mu\ge P_0^{-5}`$ and $`N\le H^{32/\kappa}`$. Each list may be split dyadically, with exponent in base $`H`$ between $`a-o(1)`$ and $`8b/\kappa+o(1)`$. Choose $`b`$ sufficiently small that every sum of nine such exponents is below $`\min(\kappa/100,.0005)`$ and the individual exponents meet the one-role hypotheses.

Use the exact determinant identity and a tensor test on its compact support as in Transfer §4. Split into coefficient scales $`H/Q_i`$ with fixed signs, retaining $`Q_1\gg H/h_2`$ and comparable largest two $`h_i/Q_i`$ on every piece by the equation. Let $`B_i(\theta)`$ now denote the resulting multiplier sums, distinguishing these from the endpoint parameters $`B_i`$. Write $`B_i(\theta)=Z_i+R_i`$ by [the common center definition](role.md#1-single-role-estimate). With measure $`NH^2\,d\theta`$ the three-residual product has a power saving by Hölder and (1) there.

### One center

The one-center terms save a power by [Mixed](../prime-window/mixed.md). For clarity, in that proof the ordinary exponent $`\beta'`$ at a projection is now the sum of exponents of all lists still active after separating the primes dividing $`q`$. There is no auxiliary test. All estimates (3)–(6) there hold with this substitution. For (3), the products $`P_0`$ in that reference are the products of the chosen primes, with subpower reciprocal sum and multiplicities. The constant estimate uses smooth summation after fixing this product as in the [one-role proof §3](role.md#3-ruling-out-the-short-components). The operator estimates in (5) were verified for these products in [§2 there](role.md#2-the-projected-operator).
Here one can conclude immediately in the outer limit of Mixed with fixed $`\kappa`$. At equality the small-offset constant requires $`d_y=z=b=0`$ in its notation, contradicting $`b\ge(\kappa+d_y)/4`$ by (3) there. For other projections (7) there likewise requires $`d_y=b=0`$, again impossible. This uses $`\nu`$ only through its lower bound, and holds for sufficiently small upper exponents and $`\Delta`$.

### Two and three centers

Apply [Central](../prime-window/central.md), with $`P_i`$ there the product of the chosen primes in group $`i`$. We record all needed changes. The bound in (7) there uses only multiplication by $`P_i`$. The products in the three positions are pairwise coprime and squarefree. Each extra prime factor of the gcd $`G`$ in that bound requires the prime to divide the other two labels. The argument of its §3 applies one prime at a time, with the power saving unchanged as each slot costs only a subpower when other slots are fixed. The mass bound on multiples holds since each $`w_i`$ divides its original label. The large-denominator bound still gives exponent at most $`-.029`$ for the normalized label count, since $`P_i\le H^{.001}`$.

For the Poisson summation in §4 there are no exceptional triples here. In its notation

```math
\frac{Y_i}{(w_j,w_k)}
  =\frac{\max(B_j,B_k)}{(v_j,v_k)}
  \ge P^{\kappa/8}.
```

Thus in (9) there when $`\Lambda\ge H^{-\tau}`$ and $`\tau<\kappa/100`$, every effective length is $`\gg H^{\kappa/8-\kappa/100-\tau}`$. Take the strip exponent sufficiently small. For smaller $`\Lambda`$ use the crude (7) there. The central main term in (5) now uses the product of reciprocal sums of all slots. The divisor bounds needed throughout hold for labels polynomial in $`H`$, and our separation is imposed through the entire label range.

### Recovering the main term

The central expressions enter with total coefficient $`3-2=1`$. Summing as in Transfer §4, the real integral for each primitive label tuple is the corresponding continuous plane integral times the label factors and the product of reciprocal sums. The usual omitted strips have negligible area, since the second endpoint $`h_2>P^{\kappa/8}`$ by (1) on the two smaller labels.

Use [Transfer §5](../prime-window/transfer.md#5-the-geometric-kernel) with the three smooth functions to recover their integral product divided by $`N^3`$ per triple, with the same factors. The mesh of size $`L_P^{-1100}`$ in that proof gives an error smaller than any inverse power of $`\log P`$. Indeed the number of expansion terms over the dyadic label ranges and exact gcd tests is subpower and all Fourier errors save powers. With the label restrictions restored, the tensor majorant in that proof costs only $`O(1)`$ in total since the label weights are at most one. Thus the mesh error at fixed smooth tests is $`O(L_P^{-1000})`$ up to power savings.

Consequently uniformly for disjoint lists the answer equals their reciprocal product times the restricted main sum

```math
\frac1{N^3}\sum_{\mathbf v\text{ satisfying }(1)}
\prod_i f_i(v_i)\int_{\mathbb R}\chi_i,
```

with the claimed error. Here $`\chi_i`$ are the three smooth functions and the product includes their three integrals.

## 3. Making all prime choices distinct

Choose an auxiliary prime $`\lambda`$ uniformly among those in $`[(\log P)^3,2(\log P)^3]`$. Sum the calculation of §2 over all assignments of pairwise distinct residues modulo $`\lambda`$ to the $`B`$ slots. The errors sum to $`o(1)`$ by their strength. A fixed tuple of distinct primes in $`\mathcal D`$ has pairwise distinct residues with probability $`1-o(1)`$ uniformly. In fact the nonzero product of the pair differences has logarithm $`O(\log P)`$, whereas the number of choices of $`\lambda`$ is $`\gg(\log P)^3/\log\log P`$. The same comparison applies to the reciprocal main terms. Repeated primes have total reciprocal product $`o(1)`$ since $`\sum_{\pi\in\mathcal D}1/\pi^2=o(1)`$. By nonnegativity the averaged count lies between $`1-o(1)`$ and $`1`$ times the intended count. We obtain (2) for fixed smooth tests after using (1) to restore the main product at cost $`o(1)`$.

Finally, for the label-dependent intervals partition each real line into intervals of fixed mesh, and split the label weights according to the inner and outer unions of cells. Use fixed smooth minorants and majorants for each of these finitely many tests, including zero minorants for empty interiors. The difference of the resulting main terms tends to zero with the smoothing and mesh widths after the limit in $`P`$. Here $`L`$ is bounded for fixed endpoints $`a,b`$. This proves (2), including its uniformity.
