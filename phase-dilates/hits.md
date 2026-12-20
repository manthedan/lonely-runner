# Applying the phase test to simultaneous hits

[Results](README.md) · [Finite test](test.md) · [Growth](growth.md)

## 1. Reduction to a fixed pair

Use [the normalization and weight estimates in Common valuation levels](../relative-digits/progressions.md#1-normalization). For clarity we recall all the properties we use. Take $`A=2B+5`$ and choose

```math
\max(2\alpha,\xi)<\zeta<\min(\theta,\gamma-\alpha),
  \qquad 0<\eta<\zeta.
```

The inequalities in (2) give $`X\ge Nh\exp(L^\gamma)`$, which allows the cited large displacement reduction. After discarding an event of probability $`o(1)`$ we have $`X\le\max(x,y,z)/(x,y,z)\le N^A`$. At each remaining successful time choose just one ordered triple and normal, with $`c>0`$, witnessing (2). At each pair give a record of this choice weight $`w`$ equal to $`N^2`$ times its probability. Put

```math
u=(x,y)/(x,y,z),\qquad f=c/u.
```

For each dyadic band $`H/2<h\le H`$, the cited estimates through [equation (6)](../relative-digits/progressions.md#2-weight-on-a-single-pair) give

```math
\sum w\ll 1,\qquad
\sum_{f\mid m}w\le H^{-1}\exp(4L^\eta)
  \quad(0<|m|\le X).
\tag{7}
```

Those estimates use only the normalization, the pair bound on weights and the number of prime factors of the displacement. They hold before any restriction to a progression.

## 2. Frequencies at this pair

Fix a listed $`Z`$ in this band with nonempty restriction in (2), so $`n=|Z|\le N^A`$. Cover it using [Lemma 4](growth.md#1-covering-by-translates). Fix one covering translate and apply [the progression test](test.md#2-a-progression-including-its-shift) with

```math
\Delta=\exp(-L^\zeta),\qquad k=\lceil L^2\rceil.
```

As $`r=O(L^{2\alpha})`$, the integer $`M`$ there satisfies $`\log(2kM)=O(L^\zeta)`$. By [Lemma 5](growth.md#2-enlarging-the-progression) the cost in (4) is

```math
U\le n\exp\big(O(L^{\alpha+\zeta})\big).
```

Thus $`4^k\ge2U`$ eventually. Use $`R=\lfloor X\Delta\rfloor`$ and the frequencies $`j_i/x`$, where

```math
j_i\,y/(x,y)\equiv i\bmod X,\qquad 0\le i<R.
```

Since $`X\ge H n\exp(L^\gamma)/2`$ and $`\alpha+\zeta<\gamma`$, we have $`R/(2U)\ge H`$ for all large $`N`$. Lemma 3 provides at least $`H`$ indices giving phases in a single arc of length $`\Delta`$ at each third label in the translate. The arc may depend on the label.

Apply [the finite phase collision bound (5)](../phase-collisions/collisions.md#1-a-finite-second-moment) to the records in this translate with just one class at each record. Its factor $`K`$ there is at most $`1+2H\Delta`$. Using (7) bounds their weight by

```math
O\big((H^{-1}+2\Delta)\exp(4L^\eta)\big).
```

Since $`H\ge\exp(L^\theta)`$, this is negligible even after summation over all the translates, listed sets and bands, at most

```math
O_B(L)\exp\big(L^\xi+O(L^{2\alpha}\log L)\big)
```

choices. Undoing the normalization across $`O_C(N^2)`$ pairs proves Theorem 1.

## 3. Scores

Use [the excess argument in Common valuation levels](../relative-digits/progressions.md#4-excess-scores). For each fixed $`\rho>0`$ the total positive excess where $`\lambda>L_\rho N`$ is $`O_{C,T}(\rho)`$ for a sufficiently large $`L_\rho`$. Otherwise choose one shortest relation. Where it vanishes also on the hit numerators we have $`h=\lambda`$ by primitivity and distinct centers. Theorem 1 with $`B=2`$, using the union of the three lists of speeds, makes the probability of any such occurrence under (3) tend to zero. Uniform integrability therefore makes this contribution negligible.

A nonzero integer level of the shortest relation requires $`3T\lambda\ge N`$. Thus $`\max(x,y,z)/(x,y,z)\ge X\ge N^2\exp(L^\gamma)/(3T)`$. The same individual nonzero-level bound used in the cited argument gives at most $`\pi+O_{T,\rho}(1/(NX))`$ per triple. The errors sum to $`o(1)`$. Let $`\rho`$ decrease to zero to conclude Theorem 2.
