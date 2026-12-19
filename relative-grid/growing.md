# Short equations at a relative height

[Main results and proof index](README.md)

## 1. Statement

Use $`P\to\infty`$, $`P\le N^{1/3+o(1)}`$ and call a bound $`P^{o(1)}`$ subpower. In each role take $`O(N)`$ distinct positive integer labels v, written with one common positive integer G as

```math
v/G=l_v/d_v,\qquad (l_v,d_v)=1,\qquad
l_v\le NP^{1+o(1)},\qquad d_v\le D=\exp((\log\log P)^2). \tag{1}
```

Only positive-weight triples matter. Give each one a primitive relation

```math
ax+by+cz=0,\qquad abc\ne0,\qquad h=\max(|a|,|b|,|c|),
```

using the actual labels. Every participating pair has reduced height $`>NP^\lambda`$ for some fixed $`\lambda>0`$. Write

```math
g=(x,y,z),\quad u_x=(y,z)/g,\quad u_y=(x,z)/g,\quad u_z=(x,y)/g,
  \qquad a'=a/u_x,\quad b'=b/u_y,\quad c'=c/u_z.
```

The three $`u_i`$ are pairwise coprime and divide the corresponding coefficients. Use

```math
0\le w(x,y,z)\le1/h,\qquad
\sum_{z:\,b_0\mid c'} w(x,y,z)\le K/b_0\quad(b_0\ge1) \tag{2}
```

for each pair and each permutation, with $`\log K=O((\log\log P)^3)`$, $`K\ge1`$. At two of the three pair positions require a constant total load. A fixed common rescaling of the bounds is harmless.

**Growing estimate.** If

```math
(\log P)^{1/2000}\le\log h=o(\log P)
```

uniformly, the total weight is $`o(N^2)`$ under either of the following hypotheses.

1. **Rational values at each anchor.** For any order of the positions and each anchor x in the first, assign nonzero rational numbers $`t_y,t_z`$ to its neighbors in the two other roles, consistently for all edges there. Suppose

```math
b t_y+c t_z=0,\qquad
|t_v|\le NP^{O(1)},\qquad \operatorname{den}(t_v)\le P^{o(1)}. \tag{3}
```

Write $`\tau_P(n)`$ for the number of divisors supported on primes $`\le P^{20}`$ of a nonzero integer n. In each order, except at $`O(N^2 P^{-c_0})`$ starting pairs for some fixed $`c_0>0`$, require

```math
\tau_P(\operatorname{num}(t_y))\le P^{o(1)}, \tag{4}
```

using the reduced numerator. These hypotheses are needed only after deleting negligible weight.

2. **Ordinary or grid roles.** Each role is of one type. At an ordinary role, in any fixed denominator layer no grid $`a[1,NP^\kappa]`$ contains $`NP^{-\kappa}`$ of the $`l_v`$ for some fixed $`\kappa>0`$. A grid role splits into subpower many pieces, each with a constant denominator and its numerators on $`a[1,NP^{o(1)}]`$ for a positive integer a. In each positive-weight grid and ordinary pairing, require the following for each piece of the grid role and layer of the ordinary role, for some fixed $`\rho>0`$. The ordinary numerators in that layer paired with that piece in any positive-weight triple satisfy

```math
\sup_{s\in\mathbb Z}\#\{l_v\in s+a[-NP^\rho,NP^\rho]\}
  \le NP^{-\rho}. \tag{5}
```

All integer progressions use integer indices. No condition between grid pieces is required.

Here is a sufficient criterion for (4), also used in the proof. Suppose the pairs are supported on subpower many products of row lists in the plane, with each $`t_y`$ a determinant of the corresponding two rational rows. Denominators are subpower, and after splitting by them and clearing them the rows in each list are distinct in a common integer box of lengths $`I,J\ge1`$ with $`IJ\le NP^{o(1)}`$. At least one row in each pair has two nonzero coordinates. Then (4) holds. The same is true for subpower rational factors of subpower numerator and denominator multiplying the determinants. See [Records §1](records.md#1-the-determinant-test).

The proof of the estimate starts in [Regularity](regular.md), continues in [Records](records.md), and finishes in [Regularity §4](regular.md#4-the-last-count). The arguments work when $`\log N/\log P`$ is unbounded. We use the shorter equation estimates only in the second hypothesis.

## 2. Application to central scores

For label v use hits with numerator $`m_v`$ and $`|vt-m_v|\le C/N`$ for fixed C. Use nonnegative periodic scores bounded by one, only on triples of distinct centers with

```math
ax+by+cz=a m_x+b m_y+c m_z=0. \tag{6}
```

Use one relation per triple as in §1, $`h=P^{o(1)}`$. In addition to (1) and the pair height hypothesis use either condition of §1 and the following pointwise caps.

* Either the total score through any pair at each time is bounded by a constant,
* or this holds at two pairs and at the third it is at most K. In that case at the third pair also require a constant bound on the sum, over centers of the completing position, of the maximum score per center. Require each completing label to win on at least a fixed fraction of its numerators against the list of such labels, or against a containing list.

If the least h tends to infinity, the total expected score tends to zero. If some role is sparse in the sense $`E_+=o(N^3)`$, the same holds with no lower bound on h.

Indeed rescale the integrated scores by a small constant times $`N^2`$. The bounds (2) follow as in [Vector recovery §3](../dense-boxes/vector-recovery.md#3-bounded-equations-in-hit-scores). The central section bound gives $`O(1/h)`$ since the errors fit a fixed box. At a pair $`x,y`$ the displacement $`(xm_y-ym_x)/(x,y)`$ is a nonzero multiple of $`c'`$, by the cross product of $`(x,y,z)/g`$ and the numerator vector. It has magnitude $`O(R)`$ for $`R=\max(x,y)/(N(x,y))`$, and each such value has probability $`O(1/(N^2R))`$. This gives (2) on counting multiples and applying the cap. Thus §1 applies above its lower cutoff.

For the smaller growing heights use [small equations](../rescaled-triples/README.md#1-statement) or [one discarded](../mixed-triples/README.md#1-result) directly on the actual labels and caps at the two or three reliable pairs. The scale adjustment at the end of [Vector recovery §3](../dense-boxes/vector-recovery.md#3-bounded-equations-in-hit-scores) works with $`Q=P^\lambda`$, $`H_*=\exp((\log P)^{1/2000})`$. In detail, its scale selection gives $`T\le20\log H_*`$, so $`N\ge\exp(T^{1000})`$ for all large P. Moduli and numbers of terms in the residue replacements are at most $`\exp(O((\log H_*)^3))=Q^{o(1)}`$, giving total error $`Q^{-1+o(1)}`$. Proportional represented vectors would give a pair of height at most $`N\exp(O(T^{30}))<NQ`$. These are exactly the uses of the power separation in those proofs. The speeds have no upper bound there. Fixed rescalings of N for the common hit radius or splitting each role into a bounded number of pieces change none of these estimates. In particular these arguments do not require K to be small at the scale of the least h.

For a fixed equation the nonzero coefficients and Cauchy–Schwarz applied first to the third label, then to differences of the first two, bound its solution count by $`O(N^{1/2}(E_+(V_1)E_+(V_2))^{1/4})`$, taking a sparse role first. This is $`o(N^2)`$, and the individual bound in (2) suffices. A slowly growing cutoff removes all bounded heights together. These arguments prove both assertions of this section.
