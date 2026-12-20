# The progression test on actual hits

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-progressions-of-growing-rank).

## 1. Normalization

Take $`A=2B+5`$. On $`D_0>N^A`$ there is at most one primitive normal up to sign of height at most $`N^B`$ orthogonal to the labels alone. Otherwise the cross product of two independent such normals is a nonzero integer multiple of $`(x,y,z)/G`$ of height at most $`2N^{2B}`$. Thus on these triples choose the unique such normal where it exists and its height is at least $`\exp(L^\theta)`$. Selecting just one witness at each successful time gives central scores with all completion caps one, and the minimum normal height tends to infinity. The [central part of Three hits, Theorem 2](../central-unbounded/README.md#2-a-raw-estimate) gives probability $`o(1)`$ with no energy hypothesis. Henceforth restrict to $`D_0\le N^A`$.

By [the content identity](../common-factors/README.md#1-the-estimates), the cross product of $`(x,y,z)/G`$ and the numerator vector is $`\pm d(a,b,c)`$. Thus

```math
f:=c/u=|D_{xy}|/d,\qquad
d h\le 2T D_0/N.
```

The pair bound in [Choices](prime.md#1-choices) discards $`0<|D_{xy}|<X/(NL)`$ with total cost $`O(1/L)`$, since each nonzero displacement costs at most $`2T/(NX)`$ at this ordered pair. In particular $`X\ge NhL^{f_N}`$ implies $`d\ge L^{f_N-1}`$ on the rest. This proves the replacement in the statement once the original assertion holds.

Use [$`\ell=\log L`$ as before](prime.md). Discard all pairs with $`X\le N^A`$ and $`\omega(|D_{xy}|)>\ell^2`$ at total cost $`o(1)`$ by the same second-moment calculation, which uses only this bound on the pair height.

Fix $`0<\eta<\xi`$. By [Theorem 1](README.md#1-the-relative-gcd) and [the speed ratio lemma](fast.md), at negligible further cost we have $`u\le\exp(L^\eta)`$ and $`z\le x\exp(L^\eta)`$. Therefore

```math
D_0\le X\exp(2L^\eta),\qquad
f\ge \frac{h X}{2T L D_0}\ge h\exp(-3L^\eta). \tag{5}
```

## 2. Weight on a single pair

Choose one witnessing ordered triple on the surviving event by a measurable rule. At each pair $`x,y`$, keep a record for each choice of $`z`$ and primitive normal, with weight $`w`$ equal to $`N^2`$ times the probability of its selection. For all positive integers $`b'`$ the sum over records with $`b'\mid f`$ satisfies

```math
\sum_{b'\mid f} w\ll 1/b'
```

by $`f\mid D_{xy}`$ and the pair bound. In particular the total weight at this pair is $`O(1)`$.

Restrict to one dyadic band $`H/2<h\le H`$, then to one listed progression capturing $`z`$ and satisfying the last inequality of (2). For $`0<|m|\le X\le N^A`$ we have

```math
D_m:=\sum_{f\mid m} w\le
  H^{-1}\exp(4L^\eta). \tag{6}
```

Indeed $`\omega(f)\le\ell^2`$, so the number of possible $`f\mid m`$ is $`\exp(O_A(\ell^3))`$. Each prime is chosen from $`O_A(L)`$ possibilities and its exponent from $`O_A(L)`$ possibilities, with at most $`\ell^2`$ such choices to make. Sum the preceding weight bound with $`b'`$ equal to each such $`f`$, using (5).

## 3. The growing rank

Choose $`\xi<\zeta<\min(\theta,\gamma-\beta)`$, let $`\Delta=\exp(-L^\zeta)`$ and put $`T'=\lfloor X\Delta\rfloor`$. For $`0\le j<T'`$ use frequencies $`k_j`$ with

```math
k_j \frac{y}{(x,y)}\equiv j\pmod X.
```

As in [Phase collisions §2](../phase-collisions/collisions.md#2-choosing-the-frequencies-for-a-progression), partition the tuples $`(k_j p_i/x\bmod1)_{0\le i\le r}`$ into boxes of width at most $`\Delta/((r+1)L_i)`$ in coordinate $`i`$, taking $`L_0=1`$. The number of boxes is at most

```math
V(2(r+1)/\Delta)^{r+1}=V\exp(o(L^\gamma)).
```

Since $`X\ge H V\exp(L^\gamma)/2`$ on a nonempty restriction, there is a box containing a set $`S`$ of at least $`H`$ indices. For each record the phases $`k_j z/x\bmod1`$ for $`j\in S`$ are in one arc of length at most $`\Delta`$ by adding the lifted intervals according to any one representation of $`z`$.

Now apply [the finite bound (5)](../phase-collisions/collisions.md#1-a-finite-second-moment) with this one class per record, so the collision proportion there equals one. By (6) and the total weight bound the restricted weight is

```math
\ll (1+2H\Delta)\exp(4L^\eta)/H.
```

This is $`o(1)`$ even after summation over the $`\exp(L^\xi)`$ listed progressions and the $`O_B(L)`$ dyadic bands, since $`H\ge\exp(L^\theta)`$. Summing over $`O(N^2)`$ pairs and undoing the normalization proves Theorem 2.

## 4. Excess scores

To prove [Corollary 3](README.md#3-excess-in-a-score-bound), fix small $`\rho>0`$. By [the Fourier majorant](../central-unbounded/charge.md#1-two-charges-on-individual-triples) the total positive excess where $`\lambda>L_\rho N`$ is $`O_{C,T}(\rho)`$ for a sufficiently large constant $`L_\rho`$.

Otherwise choose a shortest primitive relation at every triple. On occurrences where it vanishes on the hit numerators, the normal of Theorem 2 has $`h=\lambda`$. These occurrences on the family of Corollary 3 have probability $`o(1)`$ by Theorem 2 with $`B=2`$, using the union of lists and $`X\ge Nh\exp(L^\gamma)`$. Thus their integrated score is $`o(1)`$ by uniform integrability.

The remaining part is supported on nonzero integer levels of the chosen relation on the numerators, which requires $`3T\lambda\ge N`$ by the error bound. Hence $`D_0\ge X\ge N^2\exp(L^\gamma)/(3T)`$. The [individual slice estimate](../central-unbounded/charge.md#1-two-charges-on-individual-triples) for these levels gives

```math
\pi+O_{T,\rho}(1/(N D_0))
```

as upper bound per triple. As in [the central-level reduction](../one-high-step/centered.md#1-central-levels), the error estimate uses only $`\lambda\le L_\rho N`$ and the box radii bound. The comparison of parallel sections uses the centered intervals. The displayed lower bound on $`D_0`$ suffices for summability of the error over the $`O(N^3)`$ triples. Sending $`\rho`$ to zero proves the corollary.
