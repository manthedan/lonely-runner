# The original height scale

[Main results and proof index](README.md)

## 1. A reference and a menu

Assume that the [integer estimate](README.md#1-weights) fails. Work along a sequence with total weight $`\gg N^2`$. As in [the reference choice](../relative-primes/windows.md#1-choosing-one-reference-label), we may retain this lower bound with a positive integer $`v_0`$ such that every participating label $`v`$ satisfies

```math
v/v_0=A_v/B_v,\qquad (A_v,B_v)=1,\qquad
A_v,B_v\le N^{2C}. \tag{3}
```

Indeed remove first labels with fewer than $`cN`$ second neighbors at cost $`\le cN^2`$ by the pair bound, for small fixed $`c>0`$. Choose $`v_0`$ uniformly from second labels. Each remaining record has probability at least $`c`$ that the first label has pair height $`\le N^C`$ with $`v_0`$. Multiplication of reduced ratios gives (3) on all such records.

We can require **at this point** that the $`B_v`$ belong to a set of $`N^{o(1)}`$ values. To see this follow [the common divisor argument](../relative-primes/transfer.md#2-a-small-menu-of-denominators). For $`b\ge1`$ write $`n_b`$ for the number of participating labels with $`b\mid B_v`$, counting all roles. Then

```math
\sum_b n_b\le 3N T,\qquad
T=\max_{m\le N^{2C}}\tau(m)=N^{o(1)}.
```

Call $`b`$ frequent if $`n_b\ge N/(T\log N)`$. There are at most $`3T^2\log N`$ frequent values. The sum of $`n_b^2`$ over all others is $`o(N^2)`$, so we can discard all pairs sharing such a divisor by the pair bound. On each remaining triple with $`z`$ opposite $`x,y`$,

```math
B_z\mid\operatorname{lcm}\big((B_z,B_x),(B_z,B_y)\big)\,u_z.
```

This follows prime by prime from $`\nu_p(B_v)=(\nu_p(v_0)-\nu_p(v))_+`$ and $`\nu_p(u_z)=(\min(\nu_p(x),\nu_p(y))-\nu_p(z))_+`$. Since $`u_z\mid a_z`$ and $`h=N^{o(1)}`$, the claimed menu follows by the divisor bound. These deletions precede the choice of height band. Keep all menu entries available.

## 2. A band and its divisors

Choose a band with $`S`$ a power of two,

```math
S/2\le\log h\le S,\qquad
(\log N)^{1/2000}/2\le S=o(\log N),\qquad
H=e^S,\qquad B=\log S,
```

of weight at least $`N^2 B^{-2}`$. This is possible by summing the losses over powers of two.

Put $`C_i=|a_i|/u_i`$. Require each $`C_i`$ to be admissible, meaning its part on primes $`\le \exp(B^2)`$ is at most $`\exp(\sqrt S)`$. This costs $`o(N^2B^{-1000})`$ by [the divisor bound at a pair](../rank-menus/entropy.md#1-admissible-divisors), which uses only the first estimate in (1). For every nonzero integer of magnitude $`\le N^{O(1)}`$ there are $`H^{o(1)}`$ admissible divisors through $`H`$. The small part has $`\le\exp(\sqrt S)`$ choices and the rest uses at most $`S/B^2`$ prime factors from $`O(\log N)=O(S^{2000})`$ possibilities. More precisely the logarithmic cost is $`O(S/B)`$.

At the fixed pair $`x,y`$ impose

```math
(C_z,x/(x,y))\le \exp(S/\sqrt B). \tag{4}
```

Sum the bound $`1/d`$ over larger admissible divisors of this polynomially bounded number $`x/(x,y)`$. The cost in all six orders is again $`o(N^2 B^{-1000})`$. We now have

```math
(a_i,a_j)=H^{o(1)}. \tag{5}
```

Indeed $`(a_y,a_z)\mid x/G`$ by primitivity. At a prime in this gcd, say $`p\nmid u_z`$ since $`u_y,u_z`$ are coprime, its entire prime power divides both $`C_z`$ and $`x/(x,y)=x/(G u_z)`$. Apply (4), also with the two roles interchanged.

## 3. The load at a prescribed slope

At fixed $`x,y,a_x,a_y`$, the remaining coefficient satisfies

```math
C_z\ \bigm|\ a_x\frac{x}{(x,y)}
  + a_y\frac{y}{(x,y)}. \tag{6}
```

The right side equals $`-(a_z/u_z)(z/G)`$ and is a nonzero integer of polynomial magnitude. This leaves $`H^{o(1)}`$ choices for $`C_z`$.

At fixed $`x,y`$ prescribe $`a_x/a_y`$. Formula (5) leaves $`H^{o(1)}`$ signed choices for the two coefficients. Work in bands $`e^{t-1}<h\le e^t`$ for integers $`S/2\le t\le S+1`$. By (2), $`u_z`$ has only $`H^{o(1)}`$ choices for its part outside $`\mathcal P`$. For the remaining part put $`\lambda=1/20000`$. The number of choices is at most

```math
e^{(1-\lambda)t}
\prod_{p\in\mathcal P}(1-p^{-1+\lambda})^{-1}
  \le \exp((1-\lambda)t+o(S)).
```

Indeed $`|\mathcal P|\le S^{13000}`$ for all large $`N`$, so comparing with the smallest integers above one bounds the log of the product by $`O_\lambda(S^{13000\lambda})`$. Each choice with (6) and a sign determines $`z`$, and its weight is at most $`e^{1-t}`$. Thus at any pair the total weight for a specified slope is at most

```math
H^{-\rho},\qquad \rho=10^{-5}. \tag{7}
```

We can now require $`\max_i x_i\le H^4 \min_i x_i`$. Otherwise, for instance if $`z<x/H^4`$, then $`|y/x+a_x/a_y|\le H z/x<H^{-3}`$, determining the slope uniquely by spacing. The deletion costs $`O(N^2H^{-\rho})`$.

## 4. Retaining the conditional entropy estimate

Call a family large when its weight is at least $`N^2 H^{-o(1)}`$. There is a large subfamily on **every** positive-weight restriction of which the normalized law satisfies

```math
\sum_{\{j,k\}}\mathcal H(u\mid x_j,x_k)
  \le 3\mathbb E\log h-10^{-6} S/3,\qquad u=(u_1,u_2,u_3). \tag{8}
```

Here $`\mathcal H`$ is entropy using natural logs. We detail the changes to [the conditional entropy argument](../rank-menus/entropy.md#2-a-conditional-entropy-estimate).

Use $`\mathcal P`$ in (2), restricting to its primes through $`H`$, and encode the parts outside $`\mathcal P`$ separately at cost $`o(S)`$ by (2). All three positions have light opposite slopes by (7). Use [the block partition and the valuation estimate](../rescaled-triples/entropy.md#4-partitioning-the-labels-in-the-remaining-cases) with $`d=3`$, starting at weight $`\ge N^2/(2B^2)`$ and retaining a block of weight $`\ge N^2 B^{-600}`$. For $`p\in\mathcal P`$ take $`s_i=\nu_p(x_i)`$ and the actual valuation $`\nu_p(u_i)=(\min(s_j,s_k)-s_i)_+`$. The scalar equations use $`A_i=a_i,W_i=x_i`$. Two conditional draws with unequal slopes give a nonzero determinant bounded by $`2H^2`$, divisible by the same indicated primes by elimination. Equal slopes at any pair have probability at most $`B^{600} H^{-\rho}`$ after averaging, since each slope weight in the block is still bounded by (7). Their error summed over primes with weight $`\log p`$ is at most $`B^{600}H^{-\rho}S^{13001}=o(1)`$. This proves the same median estimate, with bound $`O(B^{2000}S)`$ in (5) there.

Now use [the encoding for three light positions](../slope-path/entropy.md) with $`\eta=10^{-6}`$. Its sum of indicator probabilities is $`O(S/\log S)`$ as there. The error from $`\sum_{p\in\mathcal P}p^{-1+\eta}`$ is $`O_\eta(S^{13000\eta})=o(S)`$, and all other bounds are unchanged. Consequently the conditional entropy sum on the block is at most

```math
(1-\eta/2)\mathbb E\sum_i\log u_i+o(S).
```

Use [the pointwise information cutoff](../rank-menus/entropy.md#3-pointwise-cost-on-a-positive-portion) to retain a fixed fraction of the block with (8) on every restriction. This completes the preparation.
