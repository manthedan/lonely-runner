# Repeatedly missing one prime

[Main results and proof index](README.md)

Keep the assumptions and notation of [Factors](factors.md), in particular $`[p_c]<\eta<\nu/2`$. We show that

```math
\alpha \exp\left(-\frac{\eta}{\nu-\eta}
  \log m\sum_{i=1}^m\frac1i\right)<\frac12.
\tag{10}
```

Here $`m\ge1`$ counts the large prime factors of $`|b|`$, and logs are natural. The point is that a subset carrying half a unit of exponent still needs many of its blocks to generate the full union of their sets $`J`$.

## 1. A bound on covers

Let $`B\subseteq I`$ satisfy $`\rho_B\ge1/2`$. Then

```math
e_B+\rho_B\ge1+\nu. \tag{11}
```

Indeed otherwise (1) gives $`e_B+\rho_B\le1`$, hence $`e_B\le\rho_B`$. But then (7) forces the first case there, a contradiction.

Call a nonempty $`A\subseteq B`$ a cover when $`J(A)=J(B)`$, so $`e_A=e_B`$. By (4), while enlarging $`A`$ to $`B`$ one block at a time, $`e`$ stays constant and $`\rho`$ increases in steps of size at most $`\eta<\nu`$. All sums $`e+\rho`$ avoid $`(1,1+\nu)`$. Thus (11) already holds with $`\rho_A`$ in place of $`\rho_B`$. Every cover therefore satisfies

```math
|A|\eta\ge1+\nu-e_B. \tag{12}
```

## 2. Choosing a missing prime

Start with $`B_0=I`$. As long as $`\rho_{B_j}\ge1/2`$, choose a smaller $`B_{j+1}`$ as follows. We will ensure that $`J(B_{j+1})`$ is a proper subset of $`J(B_j)`$ whenever $`B_{j+1}`$ is nonempty. Thus at step $`j`$,

```math
e_{B_j}\le\alpha-j(\nu-\eta)
```

since every lost prime has exponent at least $`\nu-\eta`$.

Let $`k`$ be the largest integer strictly below $`(1+\nu-e_{B_j})/\eta`$, so

```math
k\ge\frac{1+\nu-e_{B_j}}{\eta}-1
  \ge (j+1)\frac{\nu-\eta}{\eta}>0.
```

Choose $`k`$ independent blocks in $`B_j`$ with probabilities $`\theta_i/\rho_{B_j}`$. No outcome can cover $`J(B_j)`$ by (12). By (4) and the union bound, for some index $`l\in J(B_j)`$ all $`k`$ draws miss $`l`$ with probability at least $`1/m`$. Retain just the blocks missing this index,

```math
B_{j+1}=\{i\in B_j:l\notin J(\{i\})\}.
```

This gives the strict decrease of $`J`$ and

```math
\rho_{B_{j+1}}\ge \rho_{B_j}m^{-1/k}
  \ge\rho_{B_j}
\exp\left(-\frac{\eta\log m}{(j+1)(\nu-\eta)}\right).
```

In particular the new set is nonempty. The procedure must stop by step $`m`$ because every nonempty set has positive $`e`$ by (5). Multiplying the bounds and using $`\rho_{B_0}=\alpha`$ proves (10).

## 3. A uniform consequence

Set $`L=1+\log(2/\nu)`$ and suppose $`[p_c]<\nu/(2L^2)`$. Use $`\eta=\nu/(2L^2)`$. Since $`0<\nu\le1/2`$, we have $`L^2>5`$. By (9),

```math
\alpha\ge1+\nu-\eta(1+\nu-\eta)/\nu>9/10.
```

But $`m\le\alpha/(\nu-\eta)\le2/\nu`$ and $`\sum_{i\le m}1/i\le1+\log m\le L`$. Thus the positive quantity in the exponent of the loss in (10) is at most

```math
\frac{(L-1)L}{2L^2-1}<\frac12.
```

This contradicts (10) since $`(9/10)e^{-1/2}>1/2`$. This proves [the uniform bound](README.md#1-the-prime-bound).
