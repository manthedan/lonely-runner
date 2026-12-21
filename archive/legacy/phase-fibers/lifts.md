# Phase differences

[Results](README.md) · [Local laws](local.md) · [Lines](lines.md)

## 1. Unique representatives

Use the setting of [Theorem 3](README.md#3-conditional-law-of-a-phase). Work with the data measure weighted by $`1-\alpha_z`$. All assertions on this measure hold almost everywhere on $`\{\alpha_z<1\}`$.

We first show

```math
\{v\in U:v_f\in M(z)\}=\{0\}, \tag{10}
```

where $`v_f`$ denotes the diagonal finite vector. Indeed any nonzero such $`v`$ can be multiplied by a positive integer to give a nonzero $`w\in\Gamma(X)`$ with $`w_f\in M(z)`$. By (1)–(2) and (9), at all sufficiently large agreements $`p`$ this would give

```math
w\in p\Gamma(X_p).
```

But the [short-vector estimate](../phase-siegel/README.md#3-short-vectors-at-a-pair), applied just to the singleton containing its chosen prime, gives with probability tending to one a prime arbitrarily large with shortest length in that lattice arbitrarily large, in the Euclidean coordinates of $`X`$. In particular, for each fixed lower bound on both quantities, such a prime exists almost surely. Taking countably many bounds contradicts the finite norm of $`w`$. This proves (10), equivalently the injectivity assertion.
For any $`x,y\in G_C`$ take measurable representatives in the coordinates of $`\Gamma(X)`$. To check $`y-x\in E_z`$ ask whether the difference of the two finite representatives lies in $`M(z)`$ after adding a diagonal rational vector. This is a countable Borel test. Since $`M`$ is Haar-null by Theorem 2, every such coset is Haar-null in the solenoid. By (10) the successful rational correction is unique. Add it to both real and finite differences to obtain the lifted difference $`V_z(x,y)`$.

Under a pair change (4) the phase changes by an [affine map](../phase-joint/tests.md#1-transport-with-additional-observations) of linear part $`q/d`$. Translation cancels in the difference and the module becomes $`(q/d)M(z)`$ by Theorem 2. The unique lifted difference therefore becomes precisely $`(q/d)V_z(x,y)`$. In particular these differences add within a class.

## 2. The singular mass

By the [sequence theorem](../phase-sequences/README.md#2-result), under $`\rho_z`$ the finite representatives have only countably many possible sequences of digits at regular agreements, up to null sets. For two representatives with the same sequence, their finite difference at every sufficiently large agreement $`p`$ belongs to $`pK_p(X_p)=M_p(z)`$. Here the cutoff can depend on $`z`$ alone by Theorem 2. Elsewhere outside that cutoff the finite difference belongs to $`K_\ell(X)=M_\ell(z)`$ by integrality of the representatives.
At each of the remaining finitely many places a compact set meets only finitely many translates of the open module $`M_\ell(z)`$. Thus each digit sequence contributes at most finitely many cosets of $`E_z`$. This proves the countable support assertion.

In particular with $`\sigma_z=\alpha_z m_{\mathrm{Haar}}+(1-\alpha_z)\rho_z`$ define

```math
k(z,x)=\int 1_{\{y-x\in E_z\}}\,d\sigma_z(y).
```

No measurable choice of a quotient space is needed. The event $`k(z,x)>0`$ carries precisely the singular part of $`\sigma_z`$ up to null sets, since only countably many disjoint cosets have positive mass and each is Haar-null. For two independent conditional samples the probability that their difference belongs to $`E_z`$ is the sum of the squares of those masses.
