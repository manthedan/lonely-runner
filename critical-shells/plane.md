# Dependent triples with two horizontal coordinates

[Main results and proof index](README.md)

## 1. The relation height

Take one [progression presentation](../pair-incidence/README.md#1-presentations-and-observations) of horizontal dimension two with $`r`$ offsets, in the joint limiting law at all principal levels. Its extended columns have real coordinates

```math
(Bj,N(vt+n),l),\qquad v=aBj+h^T l,
  \qquad (j,n,l)\in\mathbb Z^2\times\mathbb Z\times\mathbb Z^r
```

before passage to the limit. In each of three positions select arbitrary original horizontal indices in bounded boxes on finitely many layers, excluding the zero label. Let $`m_i`$ be the limiting number selected in position $`i`$ divided by $`N`$. Use a fixed error window $`[-K,K]`$ with $`K>0`$. Further deletions are allowed.

Let $`D`$ count ordered triples in which the extended columns have rank two and all pairs are independent. There is a unique primitive integral relation up to overall sign. Write $`D_M`$ for the part with relation height at most $`M`$, using the maximum absolute coefficient. Put

```math
B_0=K^2(m_1m_2m_3)^{2/3}.
```

Then for $`M\ge1`$,

```math
\mathbb E D_M\ll B_0(\log(2M))^C. \tag{9}
```

All constants here are absolute.

Indeed [the pair and completion proof](../adelic-triples/dependent.md#2-coordinates-of-a-selected-pair) applies at each fixed relation. It uses the independent pair intensity valid [in dimension two](../pair-incidence/positions.md#2-the-two-numerators). If $`\rho_i`$ are the limiting horizontal selection densities on $`\mathbb A^2\times\mathbb Q^r`$, the contribution at one signed primitive tuple is at most

```math
\frac{4K^2}{H(a)}
T_a(\rho_1^{2/3},\rho_2^{2/3},\rho_3^{2/3}).
```

The geometric mean of the three pair bounds gives the powers $`2/3`$. The two free real vertical coordinates and the single divisibility condition on their profinite coordinates give the factor $`4K^2/H(a)`$. Sum over the four sign choices up to overall sign and apply [the height cutoff (2)](README.md#1-the-theorem), using $`\|\rho_i^{2/3}\|_{3/2}=m_i^{2/3}`$. This gives (9).

## 2. A count cutoff

Assume the real extended columns under consideration have Euclidean length at most $`R`$, with $`R\ge1`$. Then for $`U>0`$ and $`B_0>0`$,

```math
\mathbb E\min(D,U)
  \ll B_0\big(\log(2R(1+U/B_0))\big)^C. \tag{10}
```

For $`B_0=0`$ all the counts vanish almost surely by (9) and exhaustion.

For $`0<\delta\le1`$ the linear lattice at the zero layer has shortest length at least $`\delta`$ except on an event of probability $`O(\delta^3)`$ by [the ordinary Haar law](../progressions/bases.md#2-joint-haar-law) and Siegel's formula in dimension three. Each nonzero layer has length at least one in its layer coordinates. Hence off this event the entire extended lattice has minimum length at least $`\delta`$.

In the real plane of any triple take the lattice cut out by that plane. Its covolume is at least $`\pi\delta^2/4`$ by packing disks of radius $`\delta/2`$. In any basis of this plane lattice the three pair determinants are integers, and their signed vector, divided by its content, gives the primitive relation. Each determinant has absolute value at most $`4R^2/(\pi\delta^2)`$ by the area bound on the corresponding pair of real columns. Therefore outside the exceptional event $`D=D_M`$ with $`M=2R^2/\delta^2`$. Use (9) there and pay $`O(U\delta^3)`$ on the exceptional event. Choosing $`\delta=\min(1,(B_0/U)^{1/3})`$ gives (10).

## 3. Winning counts

Take the same selection in all positions, a list of distinct positive speeds with one representation each and limiting normalized size $`m>0`$. Elect at most one winner at each rational center. Let $`T`$ be the number retained in the window. For integers $`s\ge3`$,

```math
\Pr(T\ge s)\ll \frac{1}{s^3}
  \left((Km)^3+(Km)^2
  \left(\log\left(2R\left(1+\frac{s^3}{(Km)^2}\right)\right)\right)^C
\right). \tag{11}
```

In particular $`T`$ has finite moments of every positive order less than three in this law.

Distinct winners give independent pairs, since proportional columns give the same rational center and this exclusion persists in the discrete local indices. Thus $`T(T-1)(T-2)`$ counts the dependent triples plus the independent ones. The independent contribution has expectation at most $`(2Km)^3`$ by [the determinant slice theorem](../determinant-slices/README.md#1-setting) applied to the full raw selection with centered window. On $`T\ge s`$ the factorial is at least $`2s^3/9`$. Capping it at $`s^3`$, bounding the capped dependent part by (10) and retaining the full independent expectation proves (11). These estimates concern the limiting law only.
