# A fourth moment of singular values

[Exchanges](exchanges.md) · [Location](location.md)

## 1. Coupled traces

Fix $`a`$ and a sequence of prime-pair experiments from [Exchanges §1](exchanges.md#1-prime-pairs). For a positive integer $`n`$ take a coupled law as follows.

* Take $`\eta`$ uniform on $`K`$. Obtain $`\eta'`$ by resampling its first $`n`$ local coordinates independently with their Haar laws and keeping the rest.
* Independently draw two independent copies $`\zeta,\zeta'`$ of the ratio vector of [Two frequencies](frequencies.md). Put $`\beta=\zeta\eta`$ and $`\beta'=\zeta'\eta'`$.

Define

```math
I_n(t)=\mathbb E\operatorname{tr}\big(R_t(\beta)
R_t(\beta')\big).
```

These integrands are bounded by one. We claim

```math
I_n(t)=I_n(at). \tag{14}
```

For each prime-pair experiment condition the coupled law on $`\eta\in pK`$ given $`p,q`$. We take both primes beyond the first $`n`$. Then each of the two marginals is exactly the experiment used in (13). The transformed pair $`(r\eta,r\eta')`$, with $`r=q/p`$, has the coupled law conditioned on $`\eta\in qK`$. Indeed the initial coordinates being resampled are multiplied by units, and the remaining coordinates stay shared. The two ratio vectors are unchanged. Averaging with the marginal weights in (7), both the source and target coupled laws tend to the original coupled law in total variation by the variance estimate there.

Use (13) in the two marginals. As $`R_t(\beta)`$ and $`R_t(\beta')`$ are conjugated by the same unitary, their trace product is unchanged. Replacing either conjugate by the corresponding target operator changes the trace product by at most the trace norm of the error, since the other operator has operator norm at most one. Taking expectations gives (14).

## 2. Independent traces

As $`n\to\infty`$ we obtain

```math
I_n(t)\longrightarrow \operatorname{tr}(L_t^2),\qquad
L_t=\int R_t(\beta)\,d\nu(\beta). \tag{15}
```

Indeed view $`R_t(\zeta\eta)`$ as a random vector in the separable Hilbert space of Hilbert–Schmidt operators, of norm at most one. Approximate it in mean square by a function of $`\zeta`$ and finitely many coordinates of $`\eta`$. The marginal errors are the same in the two copies. For $`n`$ sufficiently large the approximants are independent, giving the formula by Cauchy–Schwarz. This argument with resampling is related to the [inner product comparison for multipliers](../prime-locality/multiplier.md#2-the-multiplier-and-real-scaling-of-its-averages).

By (8) the positive operator $`L_t`$ is the matrix of $`Y_t`$ times its adjoint, so $`\operatorname{tr} L_t=1`$ and $`\|L_t\|_{\mathrm{op}}=\|Y_t\|_{\mathrm{op}}^2`$. Equations (14) and (15) give

```math
0<\operatorname{tr}(L_t^2)
  =\operatorname{tr}(L_{at}^2)\le\|Y_{at}\|_{\mathrm{op}}^2.
```

Here the trace of the square is the sum of the fourth powers of the singular values of the indicated kernel. We can either iterate the equality with one fixed $`a>1`$ or use arbitrarily large admissible $`a`$. This contradicts (2), still valid after the fixed normalizations and one spectral projection. This proves [Theorem 2](README.md#2-operator-theorem).
