# Where the minimum good time occurs

> **Open proposal.** These steps were outside the independent reviews. See the [scope of the evidence](../../blueprint.md).

Chair draft for separate review. Dependency order [W1–7](blueprint.md), [I1–6](inverse.md), then this page. [Obstructions](boundary.md) show two limits. The proof does not use either special optimization formula.

## J1. Result

Use W1. For a nonzero integer k with $`H_m(k)\to\infty`$ as in I1 and **any** arc J of the circle, put $`I=\{t:kt\bmod1\in J\}`$. Uniformly as in W1,

```math
\inf_V\mu(S(V)\cap I)=|J|\Pi+o(1).
\tag{5}
```

Every sequence within $`o(1)`$ of the global minimum also satisfies (5) with its own price on the left. There is no such converse from one proper arc. The error here is absolute in units $`m^2/N^2`$. In particular one cannot infer a relative estimate on shrinking arcs.

The same holds for a fixed number of simultaneous conditions $`k_jt\in J_j`$, with the product of lengths on the right, if for each fixed nonzero integral vector v, $`v\cdot k\ne0`$ eventually and $`H_m(v\cdot k)\to\infty`$. The restrictions rule out persistent resonances.

## J2. Two equidistribution claims

For fixed T, the two sets $`B=S(\widehat V)`$ and $`B=D`$ of W4–5 both satisfy

```math
\int_B e(kt)\,d\mu(t)=o_{C,T}(1).
\tag{6}
```

For D a further cutoff in J5 is removed last. Their masses are bounded in these units since $`\mathcal W_T`$ consists of $`O_{C,T}(m^2)`$ base intervals of length $`O(1/N^2)`$, taken with all lifts. It suffices to handle one sign as both sets are invariant under reflection.

## J3. The bounded assignment

Average the exponential on all lifts. Unless $`Q\mid k`$ it vanishes. Otherwise put $`K=k/Q`$, and use W2 with $`\Delta=F`$ on singles and $`\Delta=F-q=d-d'>0`$ on pairs, where $`F=N-d'`$. Then $`(q,\Delta)=1`$. For multiplier $`u\in[2,T]`$ at depth e the hit test is precisely

```math
j\Delta=u(d-e),\qquad |u(N-e)z-jN|\le q,\qquad 0\le j\le u.
```

Indeed multiplication by F gives the first equality modulo q, with $`j`$ the negative residual in W3. The range follows from the interval inequality. Since $`\Delta\le TL`$, for fixed T and large m both sides differ by less than q. Thus for each $`(u,j)`$ there is at most one possible e. The surviving z range is a union of $`O_T(1)`$ intervals per cell. If $`|K|/N^2\to\infty`$, direct integration over each base interval gives (6), since each costs $`O(1/|K|)`$ before normalizing. Otherwise by subsequences take $`|K|\le B_0 N^2`$ for a fixed $`B_0`$.

Reciprocity for the inverse gives

```math
e(Kx)= e_\Delta(K\bar q)
e\left(\frac Kq\left(\frac zN-\frac1\Delta\right)\right).
```

Drop $`0<\Delta<\epsilon m`$ at $`O_C(\epsilon)`$ cost in normalized mass. For fixed z and the remaining $`\Delta`$, the second factor has derivative in d bounded by $`O_{B_0,\epsilon}(1/m)`$ on this range. Replace it on short intervals of d by a function of $`\Delta`$ only, with arbitrarily small uniform error using a fixed number of intervals. Replacing $`N/q`$ in the integration weight by one costs $`o(1)`$.

## J4. Why arbitrary choices are allowed

After this approximation the sum at fixed z is of type I1 with $`n=q=N-d,\ f=\Delta`$. Membership in the set of holes is a function of q or $`q+\Delta`$. The availability of a given multiplier u at $`e=d-j\Delta/u`$ is a function of $`u q+j\Delta`$, zero when division by u is inexact or the depth is not eligible. The remaining inequalities, including $`zF<d`$ for singles and $`z(q+\Delta)>d`$ for pairs, are half-plane tests at fixed z. For each fixed accuracy they are approximated by a finite grid of rectangles on the d and $`\Delta`$ scales m. Each boundary line meets $`O(1/\delta)`$ grid squares of mesh $`\delta m`$, up to a constant depending on C and T. Their total contribution divided by $`m^2`$ is $`O_{C,T}(\delta+1/m)`$ at fixed $`\delta`$ and large m. Constant truth values cause no error. The grid indicators and all tests combine by a finite expansion of Boolean operations. This leaves exactly the product weights of I1. Since $`H_m(K)\ge H_m(k)`$, apply (4), integrate over z and send the approximation errors to zero. This gives (6) for the projected races.

## J5. Excluded lifts

D starts with the unrestricted lifts over an arbitrary subset U of q, $`d\le F<Td,\ 1/T<z<d/F`$. Treat them by J3–4 without the contacts. For each q subtract at most one congruence class $`b\mid qj+h`$, as in W5. The total cost of classes with $`b>B`$ is $`O_{C,T}(1/B)`$ by the exact lift fraction. For each remaining b the contributing q form an arbitrary subset with $`(b,q)=1`$. Sum first over lifts. Unless $`Q/b\mid k`$ the phase cancels. Otherwise $`s=kb/Q`$ is a nonzero integer divisor of k. The normalized lift contribution at a fixed x is

```math
\frac1b e\left(s\left(\frac{a_0}{q}+\frac{z}{bNq}\right)\right),
  \qquad a_0=(qj_0+h)/b,\quad bF a_0\equiv-1\bmod q,
```

where $`j_0`$ is one such lift. Use $`f=bF`$ as the modulus in I1, restricting f to multiples of b. Reciprocity gives the same expression as J3 with K replaced by s, $`\Delta`$ by f and z by $`z/b`$. Large frequencies are again disposed of by integration, with b fixed. Thus the estimates apply to the subtracted classes themselves, including any selection of q having that denominator. Let B increase to finish (6).

## J6. Selecting times and minimizing

Each fixed nonzero multiple of k also satisfies the prime condition. By (6), approximating intervals from both sides by continuous functions and those by trigonometric polynomials gives

```math
\mu(B\cap I)=|J|\mu(B)+o_{C,T}(1)
```

uniformly in J. For uniformity one can first use arcs on a fixed finite mesh and then increase its resolution. The identical argument on a finite-dimensional torus proves the assertion for several coordinates under J1.

By W4–6 on I the lower bound for the left side of (5) is at least

```math
|J|\Pi+\frac{|J| b_T}{16 A}(u/m)^2-216C u/m-o_{C,T}(1).
```

This inequality holds for each competitor with its own u. For $`|J|\ge a>0`$, optimize the quadratic to lose at most $`O_C(1/(a\log T))`$. For smaller arcs use $`\Pi=O_C(1)`$ and nonnegativity. For the upper bound use a minimizing bounded assignment, (6) and (W). Let T tend to infinity and then a tend to zero. The proof in fact gives the lower bound on the portion inside $`\mathcal W_T`$ to arbitrary prescribed accuracy at a sufficiently large fixed T. For global near minimizers, the lower bound applied to the complement gives the opposite inequality for the same list. For a product box, partition the complement into a bounded number of boxes.

## J7. Two deductions

For the reviewed consecutive and even families one may insert the coefficients from [D1](../consecutive/blueprint.md) and [A1](../beyond/blueprint.md) in W1 units. At $`k=1`$ each fixed open arc eventually contains some strict times for **every** choice of the inserted speeds. For a direct positive lower bound without the evaluated coefficients, see [K1](compact.md).

A single sequence of globally near-minimal lists has this distribution jointly for $`k_j=m^{j-1}`$, $`j=1,\ldots,r`$, for every fixed r. This follows because a nonzero fixed integer polynomial is eventually nonzero and of polynomial size. Joint behavior at a fixed number of times is distinct from an independence assertion for competing contacts at the same time.
