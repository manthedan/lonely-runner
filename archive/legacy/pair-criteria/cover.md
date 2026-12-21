# Pair mass when both hit bounds are small

[Results](README.md) · [Observations](observations.md)

## 1. Choices given invariant data

Include the residual selection $`Z`$ in the marks. Write $`B`$ for the affine factor in Theorem 2(2). It is important that the first intensity is unchanged even on this enlarged observation. Thus for $`Z`$ we have the intensity and pair decomposition

```math
\mathbb E[Z\mid B]=\mu_Z,\qquad
\mathbb E[Z^{(2)}\mid B]\le \mu_Z\otimes\mu_Z+S_B,\qquad
S_B\perp\mu_Z\otimes\mu_Z,
```

using $`\mu_Z=dg\,\alpha_Z(dx)`$, where $`S_B`$ now denotes the singular part for $`Z`$. Work given the invariant data. For the two tests use

```math
d(t)=\frac12\int |D_x\triangle (D_x+(t,0))|\,\alpha_Z(dx).
```

This is continuous, equals zero at $`t=0`$ and tends to $`z\ge1`$ as $`t`$ tends to infinity, as in [the two-position estimate](../recurrence-weight/tree.md#1-two-test-positions). Take displacements $`t_1,t_2`$ giving respectively

```math
d(t_1)=1/2,\qquad d(t_2)=2(z-1+4\epsilon).
```

The second target is strictly between zero and one by the hypotheses. One may take the first nonnegative hitting times by continuity.

As in [the rescaling argument](../recurrence-weight/counts.md#2-a-bounded-part-and-a-small-tail), choose a positive integer $`a`$ and bounded symmetric interval $`I`$ with integer endpoints so that, with the rescaled shapes $`aD_x`$, the contribution in first intensity from outside $`I\times K`$ is at most $`\epsilon`$ for each of the three test positions

```math
0,\ (at_1,0),\ (at_2,0).
```

Indeed exhaust the original sets by $`a^{-1}(I\times K)`$ with $`a`$ through factorials, using the corresponding translated sets at the two displacements. These choices can be made measurably from the invariant data. Conditional stationarity and dilation invariance ensure coverage at all three positions almost surely in each such law. All weights persist and the two symmetric difference values are unchanged at the rescaled displacements. The event

```math
E=\{U_R(I)+U_F(I)\le\epsilon\}
```

has positive probability given the invariant field almost surely. Otherwise, restricting to one of the countable interval choices on a positive invariant event with conditional probability zero contradicts [the simultaneous short vector conclusion](../joint-hulls/README.md#1-empty-windows).

## 2. The hit bounds persist

For every fixed interval among the choices,

```math
\Pr\{(Y_R\cup Y_F)(I\times K)>0\mid B\}
  \le U_R(I)+U_F(I). \tag{10}
```

Indeed repeat [the single phase argument](../residue-phases/joint.md#2-a-single-phase-at-a-time) against the finite products in [Observations §2](observations.md#2-components-and-translates-of-residue-observations). They use the smaller averaging subgroup $`(M/p)K`$ with $`M`$ fixed for the product. The large-site indicator in each real coset is invariant under $`K`$ by [the real mass formula](../residue-phases/components.md#2-the-real-mass). Thus its average under $`(M/p)K`$ is unchanged from that under $`p^{-1}K`$ for $`p\nmid M`$, since the smaller subgroup plus $`K`$ gives the larger one. This average approaches the real component probability in harmonic mean just as before. On the finite side a nonconstant character of the candidate phase with frequency $`\xi`$ survives the smaller average only for $`\xi\in(p/M)K`$. For $`p\nmid M`$ this still requires $`\xi_p\in p\mathbb Z_p`$, whose primes have finite reciprocal sum almost surely, as in the cited proof. Equivalently apply its frequency test to the nonzero frequency $`M\xi`$. This gives the finite component mean. Self-adjointness now gives both conditional large-site probabilities given $`B`$. Apply (9) to the small-mass selections and sum the resulting estimates as in that proof.

Thus at each of the three positions the chance given $`B`$ of a miss by $`Z`$ on $`E`$ is at most $`2\epsilon`$, by (10), coverage and (9) on the tail.

## 3. Two tests

Use zero and one of the two other positions, writing $`d=d(t_i)`$. Write $`N_0,N_i`$ for their coverage counts from $`Z`$. Let $`L,R`$ count points of $`Z`$ covering just the first and just the second position respectively, with tests $`A_L,A_R`$ in position and mark space. Both tests have $`\mu_Z`$ mass $`d`$. The deterministic inequality

```math
L\le LR+(N_0-1)_++1_{\{N_i=0\}}
```

holds because if $`R=0`$ and $`N_i>0`$, at least one point covers both. Take expectations given $`B`$. On $`E`$ the last two terms cost at most $`z-1+4\epsilon`$, by §2 and $`\mathbb E[N_0\mid B]=z`$. Therefore on $`E`$

```math
d-(z-1+4\epsilon)\le \mathbb E[LR\mid B]
  \le d^2+S_B(A_L\times A_R),
```

using disjointness in the last inequality. For $`i=1`$ this proves (3).

For $`i=2`$ take the lower bound with indicator $`1_E`$ and condition on $`C`$. Since $`\mathbb E[LR\mid C]=d^2`$ and $`LR\ge0`$, we get

```math
(d/2)\Pr(E\mid C)\le d^2,
```

as required for (4). Finally if the singular part vanishes almost surely, any invariant event with $`z<5/4-4\epsilon`$ would have to be null by (3) and the positivity of $`E`$. Let $`\epsilon`$ decrease to zero. This proves Theorem 3.
