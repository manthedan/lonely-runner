# Collecting nilmanifold marks

[Main results and proof index](README.md)

## 1. Setup

Use the noncomparable presentations and the notation of [Bases §§1–2](../progressions/bases.md). In one factor write $`d`$ for the horizontal dimension, $`D=d+1`$, $`r`$ for the number of offsets, $`E=\mathbb R^D`$ and $`F=E\oplus\mathbb R^r`$. Thus

```math
M_N(t)(j,n,k)=\big(Bj,N((aBj+h^Tk)t+n),k\big)
```

for $`(j,n,k)\in\mathbb Z^d\oplus\mathbb Z\oplus\mathbb Z^r`$. The original horizontal mesh $`B`$ has determinant $`1/N`$ and columns tending to zero. The original labels are integral and the shortest nonzero relation $`aBj+h^Tk=0`$ in the scaled coordinates $`(Bj,k)`$ tends to infinity.

In each factor take any fixed finite list of marks

```math
g_N(j,k)\Gamma
```

in fixed compact nilmanifolds $`H/\Gamma`$, where $`H`$ is connected, simply connected and nilpotent and we use rational Mal'cev bases. More precisely, the structure constants are rational, the successive basis tails span ideals and the ordered exponential coordinates identify $`\Gamma`$ with the integer vectors, as in [Nilsequence inputs §1](../nil/inputs.md#1-one-integer-variable). Coordinates of $`g_N`$ are polynomials of bounded degree with arbitrary real coefficients varying with $`N`$. We may use either logarithm coordinates or the ordered coordinates. The conversion maps in both directions and multiplication are rational polynomials, by [Green–Tao, Appendix A](https://arxiv.org/pdf/0709.3562) or directly by the finite Baker–Campbell–Hausdorff formula. Indeed over a nilpotent Lie algebra brackets with the $`i`$-th basis vector lie in the strictly later tail, since the induced adjoint action on the one-dimensional quotient of tails is nilpotent. Thus the changes of coordinates are triangular with diagonal one. We call group elements rational when their coordinates are rational.

The mark is to be observed at points of the extended lattice in a moving frame. It always uses the original indices, even after an integral change of frame. We allow fixed rational denominators. To study any finite set of layers $`k`$ we may specialize to these layers and take the product of the resulting nilmanifolds and maps. The same applies to a finite list of marks. Thus for the rest of this chapter we consider one map $`g_N(j)`$ in a fixed group $`H`$, independent of $`k`$. All assertions allow passage to further subsequences. Finitely many rational columns of a moving frame have fixed layers in that frame, since every change of frame preserves $`k`$.

## 2. Independent scalar coefficients

Call a finite list of sequences $`P_{i,N}(j)`$ of homogeneous real polynomials of positive degrees $`b_i`$ independent here if, within each degree $`b`$, for every nonzero fixed integer vector $`(m_i)_{b_i=b}`$,

```math
\inf_{R\in\mathcal P_b(\mathbb Z^d)}
  \left\|\left(\sum_{b_i=b}m_iP_{i,N}+R\right)\circ B^{-1}\right\|
  \longrightarrow\infty. \tag{1}
```

Here $`\mathcal P_b(\mathbb Z^d)`$ means homogeneous polynomials with integer coefficients. Use any fixed coefficient norm. This is the condition in [Polynomial phases §1](../polynomial-marks/polynomial.md#1-observations-and-statement).

Given a previously chosen independent list and finitely many new homogeneous sequences, one may retain a sublist of the new ones extending the independent list, so that each new sequence of degree $`b`$ is a sum of

* a fixed rational linear combination of the retained and previous sequences of degree $`b`$,
* a homogeneous polynomial in $`Bj`$ whose coefficients converge,
* a homogeneous polynomial in $`j`$ with rational coefficients of bounded denominators.

In fact if the full list fails (1), choose a witnessing fixed integer vector on a subsequence along which the norm stays bounded for a suitable $`R_N`$. At least one new entry has nonzero coefficient. Solve for that entry, first passing to limits of the bounded physical coefficients. Iterate on the shortened list and substitute the expressions back. All substitutions use fixed rational coefficients. For degree zero use just an integer and a bounded real part, passing to a limit in the latter.

## 3. Reduction along the lower central series

After passing to a subsequence we can write

```math
g_N(j)=
  e_N(Bj)\ \exp\!\left(\sum_i P_{i,N}(j)Y_i\right)\ c_N(j),
\tag{2}
```

where the scalar list satisfies (1), $`Y_i`$ are fixed rational vectors in the Lie algebra $`\mathfrak h`$ of $`H`$, and the two outside factors have the following properties.

* The logarithm of $`e_N(x)`$ is polynomial with coefficients converging in physical coordinates.
* The logarithm of $`c_N(j)`$ is polynomial with rational coefficients of uniformly bounded denominators.

The degrees and list lengths are bounded on the chosen subsequence. In particular this is an exact factorization in the group before taking cosets.

To prove it let $`\mathfrak h_1=\mathfrak h`$, $`\mathfrak h_{a+1}=[\mathfrak h,\mathfrak h_a]`$, and choose rational bases of these nested subspaces by rational linear algebra. Start with the identity product on the right of (2), which works modulo $`\exp\mathfrak h_1`$. Suppose the displayed form has been found modulo $`\exp\mathfrak h_a`$. The logarithm of the quotient of the desired map by the current product belongs to $`\mathfrak h_a`$ and is polynomial in $`j`$, since all factors have this property. Project it to $`\mathfrak h_a/\mathfrak h_{a+1}`$. Apply §2 to the homogeneous parts of its scalar coordinates there, keeping the previous scalar list.

This quotient is central in $`\mathfrak h/\mathfrak h_{a+1}`$. Thus, modulo $`\exp\mathfrak h_{a+1}`$, we may add the resulting physical polynomials to $`\log e_N`$, the bounded-denominator terms to $`\log c_N`$, and the retained scalar combinations to the middle exponent using fixed rational lifts. In the latter step a coefficient already present simply has its vector $`Y_i`$ changed by the rational correction. The product now works at the next level, and the updated scalar list remains independent. All maps still have polynomial logarithms of bounded degree, by the finite group law. The lower central series terminates, proving (2). Zero directions may be omitted.

## 4. Reading the right factor

Fix an integer denominator $`s\ge1`$ and restrict to $`j\in s^{-1}\mathbb Z^d`$. For some fixed integer $`m`$ the coset $`c_N(j)\Gamma`$ depends only on $`sj\bmod m`$, with values in a fixed finite list of rational cosets. To see this, express

```math
c_N(j)^{-1}c_N(j')
```

in ordered exponential coordinates as polynomials in the two integer tuples $`sj,sj'`$. Their denominators are bounded, and they vanish on the diagonal. Thus a fixed common multiple $`m`$ of all possible denominators suffices. For the finite lists of representatives, the coordinate tuples of $`c_N(j)`$ have bounded denominators. Any two such tuples congruent modulo a sufficiently large fixed integer give the same coset, by the same group-law calculation in the coordinates. This proves finiteness. Along a subsequence fix the coset table and rational representatives $`c_\rho`$, where $`\rho=sj\bmod m`$.

For each such representative, $`\operatorname{Ad}(c_\rho^{-1})`$ has rational entries by the nilpotent exponential formula. Hence rational Lie vectors in any fixed rational basis multiplied by sufficiently divisible integer coefficients exponentiate into $`c_\rho\Gamma c_\rho^{-1}`$. Indeed conjugate the exponential and use the rational coordinate change with zero constant to obtain ordered integer coordinates. The same integer can be used for the finitely many representatives. These observations allow the middle factor in (2) to be read on finite covers in the next chapter.
