# Passing to the entire sequence

[Results](README.md) · [The pullback bound](pullback.md)

## 1. Testing any diffuse part

Suppose the law of (2) fails to be purely atomic on a positive mass of data. Choose $`0<\tau<1`$ and an event $`E`$ of positive $`\nu`$-measure on which the part outside all atoms has mass at least $`\tau`$. At each $`z\in E`$ restrict $`\rho_z`$ to the inverse image of this nonatomic part, then normalize to a probability $`\rho_z^\circ`$. This is measurable since the mass at the realized sequence is the decreasing limit of masses at its initial segments. For measurability one may fill all coordinates outside $`A(z)`$ with zeros.

For fixed $`Y`$ and $`z\in E`$, the projection of this law on (2) at primes above $`Y`$ still has no atoms, since the omitted coordinates have only finitely many possibilities. Consequently, writing $`a(z;Y,T)`$ for the maximum point mass of the vector on $`A(z)\cap(Y,T]`$ under $`\rho_z^\circ`$, we have

```math
\lim_{T\to\infty}a(z;Y,T)=0.
```

Indeed its square is bounded by the coincidence probability for two independent draws on those coordinates, decreasing to zero. By bounded convergence we can choose $`m=m(H)\to\infty`$ as slowly as needed, with $`m=o(H)`$, so that for $`Y=\exp(e^m)`$,

```math
\int_E a(z;Y,\exp(e^{H/2}))\,d\nu(z)\longrightarrow 0. \tag{26}
```

Use this choice throughout [the exchange](profiles.md). All estimates there and in [the bound (25)](pullback.md#2-success-on-many-branches) permit such slow growth.

## 2. A sixth moment

Consider any successful source from (25). By the triangle inequality for a mixture of probabilities, for every row of positive $`f`$-mass,

```math
|\widehat\rho_z^\circ(v/m_0)|\ge .99.
```

Indeed this restriction has weight at least $`\tau`$ in $`\rho_z`$. We did not require the restricted measure to be transported to other sources.

Take two independent phases $`x,x'`$ of law $`\rho_z^\circ`$. Let $`y=x/m_0`$ and $`y'=x'/m_0`$ in the solenoid, using its rational scalar action. Always use the representatives of §1 of the statement. Then

```math
\mathbb E\sum_v f(v)\chi_v(y-y')
  =\sum_v f(v)|\widehat\rho_z^\circ(v/m_0)|^2\ge .99^2.
```

In particular the modulus of the character average exceeds $`1/2`$ with probability at least $`1/2`$.

Write $`t=y_\infty-y'_\infty\in[-1,1]^r`$ in the chosen basis. Each finite character in the average uses only the image $`b`$ of $`y_f-y'_f`$ in

```math
G=K_f(X)/(dK_f(X_0))\simeq\prod_{p\mid d}\mathbb F_p
```

by (22), since $`v\in\mathcal M^*`$. Its character there, denoted $`\psi_v`$, determines $`v\bmod\Gamma^*(X)`$ by local duality. For fixed $`t`$ we have

```math
\frac1d\sum_{b\in G}
  \left|\sum_v f(v)e^{2\pi i vt}\psi_v(b)\right|^6
  \ll\sum_u(f*f*f)(u)^2\ll \frac1d. \tag{27}
```

Here $`vt`$ uses the basis coordinates, and we use the convention of positive real sign for the phase character. For the first inequality cube the inner average and apply Parseval. Rows $`u`$ giving the same character differ by $`\Gamma^*(X)`$ and have length at most $`6B`$. There are boundedly many in that ball per character by the basis bounds in (25), so Cauchy gives the inequality. The second uses the supremum in (25) and unit total mass.

The inner average is uniformly Lipschitz in $`t`$ by the same basis bounds and bounded row lengths. Take a fixed finite net fine enough that modulus above $`1/2`$ anywhere implies modulus above $`1/4`$ at a net point. By (27) this leaves only boundedly many possible $`b`$. On multiplying $`y,y'`$ by $`m_0`$ and reducing the representatives again, each real carry belongs to $`\{0,\ldots,m_0-1\}^r`$. The finite difference therefore changes to $`m_0 b`$ up to a bounded list of shifts.

We conclude that with probability at least $`1/2`$ the difference of the two original digit vectors on $`A(z)\cap(Y,T]`$ belongs to a list of bounded size. All bounds are independent of $`H`$ on the selected sources. But for each prescribed difference its probability is at most $`a(z;Y,T)`$ by conditioning on the second sample. Since $`T\ge\exp(e^{H/2})`$, this contradicts (26) and the positive lower bound for the mass of successful sources. This proves the theorem.
