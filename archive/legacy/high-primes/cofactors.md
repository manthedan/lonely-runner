# Restrictions on the three cofactors

[Main results and proof index](README.md)

We use the hypotheses, notation, rules, and limiting convention from [the main theorem](main.md) through §8. We work on any large family at $`\mu>5/2`$, passing to further large families to specify factors and take limits. Here we use the proof in main §2 onward excluding any fixed-margin violation on a family of weight $`N^{2-o(1)}`$. A deletion of $`o(N^2)`$ alone would not justify this convention. Write

```math
|i|=p_i s_i,\quad \gamma_i=[s_i]\le L,\quad \pi_i=[p_i]=\alpha-\gamma_i
  \qquad(i=a,b,c),
```

where $`p_i`$ is the large prime from that theorem. Put $`h_0=1-\alpha,\ \rho=\mu-5/2`$, so

```math
L=1/2-\rho-2h_0,\qquad \lambda=\alpha-L=\mu-1-\alpha>1/2.
```

**Proposition.** The following restrictions hold.

1. The three $`\gamma_i`$ differ pairwise by at most $`h_0`$.
2. If $`\gamma_c>h_0`$, specifying $`x,y,p_c`$ specifies factors of $`s_a,s_b`$ of exponents at least $`\gamma_c-h_0`$. In particular the unspecified parts have exponents at most $`2h_0`$. The conclusion holds in every permutation.
3. If $`\gamma_c>h_0`$, any divisor of $`c`$ specified by $`x,z`$ has exponent at most

```math
\min(L/2,\,L-\gamma_c).
```

It must divide $`s_c`$. The same applies to $`y,z`$.
4. If $`\gamma_c>h_0`$ then at many settings of $`x,y,p_c`$, the cofactor $`s_c`$ takes at least $`N^{\gamma_c-o(1)}`$ distinct values, while the other two cofactors can be fixed at a cost described in §3.

## 1. Predicting the other cofactors

We record a first-crossing inequality directly from [main §3](main.md#3-a-weighted-path-calculation). If $`S=p_l+p_r>0`$, without assuming $`p_l,p_r\le\beta`$,

```math
\mu\le2-2\beta+S+\min(p_l,p_r)\le2+p_l. \tag{1}
```

Indeed the proof there gives $`\mu\le1-\beta+jS+q`$, $`(j-1)S\le1-\beta`$ at the first even crossing $`k=2j`$, and $`\mu\le1-\beta+(j+1)S,\ jS-q\le1-\beta`$ at the first odd crossing $`k=2j+1`$, where $`q=\min(p_l,p_r)`$. In the last bound of (1) we used $`p_r\le\beta`$.

Suppose $`\gamma_c>h_0`$. Apply [main §4, (4)](main.md#4-what-specifying-a-divisor-costs) with $`d=p_c`$. It applies since

```math
L<\lambda\le\pi_c<2\alpha-1\le\alpha.
```

The factors $`A_d\mid a,B_d\mid b`$ specified by $`x,y,p_c`$ both have exponent at least $`\gamma_c-h_0>0`$. Their exponents sum to at most $`\alpha`$.

In fact no divisor of $`b`$ specified by $`x,y,p_c`$ can contain $`p_b`$. If it did, prescribe this divisor in the path calculation for $`d=p_c`$. We get $`p_l=\alpha-f\le\gamma_b\le L<1/2`$, so (1) rules out $`S>0`$. Thus $`p_l=0`$ and the path has specified a divisor of $`b`$ of exponent $`\alpha`$. Together with the positive exponent of $`A_d`$ this contradicts Rule 1 in [main §2](main.md#2-restrictions-and-two-counting-rules).

The same argument excludes $`p_a`$ in the specified factors of $`a`$. Consequently $`A_d\mid s_a,\ B_d\mid s_b`$, proving the lower bounds on the specified parts and in particular $`\gamma_a,\gamma_b\ge\gamma_c-h_0`$. Applying this to the largest cofactor proves part 1. Subtracting the lower bounds from $`\gamma_i\le\gamma_c+h_0`$ proves part 2.

## 2. Upper bounds without the opposite prime

Again $`\gamma_c>h_0`$, so $`p_c`$ serves as $`d_*`$ in [main §4](main.md#4-what-specifying-a-divisor-costs). Let $`C_0\mid c`$ be specified by $`x,z`$, with $`u_0=[C_0]`$. By the unconditioned bound in the proof of (5) there, $`u_0\le L/2`$. Thus $`C_0\mid s_c`$.

Use $`d=s_c/C_0`$, of exponent $`\tau=\gamma_c-u_0\le L`$, and prescribe $`C_0`$ at the right vertices $`x,z`$ of the path. Take $`F,C_1`$ as there, so $`u=[C_1]\ge u_0`$ and $`f=[F]\le L-\tau`$ by (5). In particular

```math
\beta+p_l=2\alpha-\tau-f\ge2\alpha-L=\mu-1>1.
```

Hence the length-two inequality gives

```math
\mu\le1-\beta+p_l+2p_r
  =1+2\alpha-\tau-f-2u,
  \quad\text{so}\quad \tau+f+2u\le L.
```

This proves $`u_0\le L-\gamma_c`$, as claimed.

The same calculation also shows that for any divisor $`F_0\mid b`$ specified by $`x,y,s_c/C_0`$, one has

```math
[F_0]+u_0\le L-\gamma_c.
```

Prescribe $`F_0`$ at the left ends too.

## 3. Fixed prime slices and an extra restriction for a slower speed

Take $`\gamma_c>h_0`$. Use a common dyadic band for $`p_c`$ with scale $`P=N^{\pi_c+o(1)}`$. At each $`x,y,p_c`$ the total weight is at most $`N^{o(1)}/P`$, and for fixed $`s_c`$ it is at most $`N^{-\alpha+o(1)}`$, by the two opposite bounds with $`p_c`$ and $`p_c s_c`$. Of the at most $`N^{2+\pi_c+o(1)}`$ settings of $`x,y,p_c`$, we can therefore keep $`N^{2+\pi_c-o(1)}`$, each with weight $`N^{-\pi_c-o(1)}`$ or more and at least $`N^{\gamma_c-o(1)}`$ distinct values of $`s_c`$.

First fix one of the assignments $`A\mid s_a,\ B\mid s_b`$ from §1 at each setting by retaining productive list entries on a large family, then apply the preceding argument. At every retained setting one can fix $`s_a,s_b`$ at a further cost of at most

```math
N^{\gamma_a+\gamma_b-[A]-[B]+o(1)}\le N^{4h_0+o(1)}
```

in weight as a factor. Thus after fixing, at least $`N^{\gamma_c-E-o(1)}`$ distinct values remain by the per-value bound, where $`E=\gamma_a+\gamma_b-[A]-[B]`$. We only assert the full count of part 4 before this loss. At fixed $`x,y,p_c,s_a,s_b`$ the vectors $`(\pm p_a,\pm p_b)`$ belong to the lattice

```math
s_a x\,u+s_b y\,v\equiv0\pmod{p_c}
```

of determinant $`p_c`$. Up to sign, the values of the corresponding linear form divided by $`p_c`$ are exactly the scaled labels $`s_c z`$. Each such nonzero value has only subpower many factorizations. This describes a lattice slice of area on the exponent scale $`\pi_a+\pi_b-\pi_c`$, measured relative to the lattice determinant, with at least $`N^{\gamma_c-4h_0-o(1)}`$ scaled labels after the fixing cost.

We may strengthen Rule 1 in the main proof. Let $`\omega=[M/z]`$ (that is, the limiting exponent of $`M/z`$). If $`\omega>0`$, then $`x,y`$ are both fast. In that rule the possible ratios $`r/s`$ lie in an interval of length $`N^{[B]-[A]-\omega+o(1)}`$, since

```math
\frac r s=-\frac{By}{Ax}\left(1+\frac{cz}{by}\right).
```

The same spacing and counting proof therefore gives, for any $`d\mid c`$ with $`[d]<\alpha`$,

```math
[A]+[B]\le\alpha-\omega
  \quad (A\mid a,\ B\mid b\ \text{specified by }x,y,d).
```

The single-slope term is still negligible by $`[d]<\alpha`$. With $`d=1,\ A=B=1`$, and with $`d=p_c`$ and the assignments in §1 whenever $`\gamma_c>h_0`$, we obtain

```math
\boxed{\ \omega+2(\gamma_c-h_0)_+\le\alpha.\ }
```

This also holds at $`\omega=0`$ by the original Rule 1.

## Scope

These are necessary restrictions, with part 4 an existence assertion after the stated selections. For example the inequalities do not exclude $`\gamma_a=\gamma_b=\gamma_c=0`$ and all three speeds fast. A lattice slice need not be a dense subset of its containing lattice box. Even if many such slices overlap, opposite divisor bounds on newly formed same-side triples would need a separate proof.

## 4. Additional consequences with an absolute displacement bound

Use the individual central hits and normalization of [main §9](main.md#9-central-hits), at either pair with an absolute bound. Fix $`\delta>0`$ and restrict to $`\mu>5/2+\delta`$. After the usual small-displacement deletion, write

```math
t=\log_N R=\mu-1+o(1),\quad v=\log_N p_c,\qquad
w=\log_N |k|=t-\alpha+o(1),\qquad
\gamma_c=\alpha-v+o(1).
```

Here these letters refer to the actual exponents on the hit, without a prior passage to a limiting family. Recall that $`v\ge w-o(1)`$, and $`v,w`$ both exceed $`1/2`$ by a fixed margin.

**Conditional nonconcentration.** At every fixed $`x,y,p_c`$ prescribe a bounded number of shrinking intervals, with arbitrary locations and uniformly $`o(1)`$ lengths. Among hits with $`\gamma_c\ge\epsilon`$ for fixed $`\epsilon>0`$, the weight with $`\gamma_c`$ or $`w`$ in one of these intervals is $`o(N^2)`$.

Indeed write the positive displacement as $`d=p_c e,\ e=|k|s_c/u`$. Then $`1\le e\le2R/p_c`$. The two factors $`|k|`$ and $`s_c/u`$ are integers of exponents $`w,\gamma_c+o(1)`$ respectively, bounded below by a positive constant. By [the short-interval divisor estimate](../triple-heights/divisors.md), the exceptional number of such $`e`$ is $`o(R/p_c)`$, uniformly in all settings. The sum over allowed primes of $`1/p_c`$ is bounded by Mertens' estimate since their exponents lie in a compact subinterval of $`(0,\infty)`$. This proves the assertion by the individual bound. The same holds for $`\alpha`$ since $`v`$ is fixed in the conditioning.

One consequence is that $`v-w`$ within $`o(1)`$ of zero costs $`o(N^2)`$, with no lower bound needed on $`\gamma_c`$. In fact if $`\gamma_c\le\epsilon`$, we would have $`v=t/2+O(\epsilon)+o(1)`$, costing $`O(\epsilon)+o(1)`$ at each pair by the reciprocal prime estimate. Use conditional nonconcentration in the other case and let $`\epsilon`$ decrease to zero. Equivalently the endpoint $`\gamma_c=L+o(1)`$ is negligible. Given any fixed small allowed loss as a fraction of $`N^2`$, the upper bound on $`\gamma_c`$ may thus be replaced by $`L`$ minus a sufficiently small fixed positive gap at the two absolute pairs.

**A smaller bound when the cofactor is small.** In [main §9](main.md#9-central-hits) restrict to hits with $`\gamma_c\le L/2+o(1)`$ at the pair being charged. Then $`v\ge(\mu-1)/2-o(1)`$. In particular for $`\mu>2+\theta`$, where $`1/2<\theta<1`$, the restricted central weight is at most

```math
\big(\log(2/(1+\theta))+o(1)\big)N^2.
```

This follows simply by summing over primes of exponent in $`[(1+\theta)/2-o(1),1+o(1)]`$ at each pair. It applies, in particular, to the purely prime case in which the corresponding cofactor has exponent zero. By itself this is insufficient to exclude the purely prime case.
