# Comparing earlier primes

[Main results and proof index](README.md)

Choose dyadic $`h\ge h_0`$ tending to infinity sufficiently slowly that, with $`\mathcal A=\mathcal P_h`$, all its primes are below $`P_N`$ and the deletion cost in (12) times $`|\mathcal A|`$ tends to zero. To make the choice explicit, the equal prime and cross terms in (12) cost

```math
O\left(P_N^{-1}+\sum_{l\ge P_N} l^{-1-c}\right)
```

for a fixed positive $`c`$, by the threshold in (7), reducing $`c`$ if necessary. The last term in (12) costs $`O(\exp(-\epsilon H_*/3))`$ by its proof. Thus $`h=h_0`$ works since $`\log|\mathcal A|\le\exp(2h_0)=H_*^{o(1)}`$. We have (3) for this block.

Apply the [earlier agreement argument of Late primes](../late-primes/finish.md) using (14)–(15). Here are the details, including the use of the averaged width bounds at the output.

At each $`l\in\mathcal A`$ put $`e=\min(\nu_l(x),\nu_l(y))`$. Keep temporarily just indices with $`l\nmid S`$ and $`\nu_l(z_i)=e`$, writing $`F_l`$ for their sum. Then

```math
\int F_l^2\,d\mu=M-o(1)
```

uniformly. Indeed the input mass with $`l\mid S`$ is $`O(1/l)`$ by $`l\mid J`$ and the pair estimate, and $`F\le1`$. A paired choice involving a lower $`z_i`$ forces irregularity at the output since its triangle has a unique lowest label. This costs $`o(1)`$ by (9), (12), (14). For higher choices, two such choices together force irregularity by using the two distinct extensions and one anchor of level $`e`$. The same estimates bound the squared integral for their part of $`F`$, and Cauchy bounds its cross term with $`F`$.

Use either anchor $`w`$ of level $`e`$, the same for all indices at this state. For each retained index give the color

```math
U_i^{-1}\left(
  \frac{n_{z_i}}{z_i/l^e}-\frac{n_w}{w/l^e}
\right)\pmod l.
```

This uses the input at that index. It is determined by the state and index because the center difference divided by $`U_i`$ is fixed by the normal and $`S`$, as in [the determinant formula for colors](../late-primes/finish.md#2-additional-agreements). Thus at the output we get the same color with $`U'`$ in place of $`U_i`$. All multipliers are units at $`l`$. A match of colors for indices $`i,j`$ gives $`l\mid D'_{z_i z_j}`$.

Cauchy on the $`l`$ colors gives matched mass at least $`(M-o(1))/l`$ before the deletions (12). On the output let $`D^+`$ count the primes of $`\mathcal A`$ dividing $`D'_{z_i z_j}`$ but not $`S`$. Summing and using our choice of $`h`$,

```math
\int D^+\,d\Pi_* \ \ge\ (1-o(1)) h M. \tag{16}
```

Each input triangle has at least $`h-2h^{9/10}`$ common primes of $`\mathcal A`$, all dividing $`S`$ and retained as common at the output by the unit scaling of displacements. Since $`S`$ has at most $`h+2h^{9/10}`$ such primes, at least $`h-6h^{9/10}`$ of them are shared. At each shared prime $`l`$ both extensions have level at least the minimum anchor level $`e`$. A lower extension would force both anchors divisible at the corresponding input, excluded by the pair deletions. Agreement of both extensions with the anchor at $`e`$ implies agreement with each other, by expansion at the least level. Thus for the maximum in (10) at the output,

```math
V\ge h-6h^{9/10}+D^+.
```

By (10) and (14) the integral of $`V`$ on $`V\ge 3h/2`$ tends to zero. Elsewhere $`D^+\le h/2+6h^{9/10}`$, contradicting (16) and (15). This proves Theorem 1.
