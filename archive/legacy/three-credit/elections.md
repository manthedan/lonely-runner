# A lower bound after adding competitors

[Main results and proof index](README.md)

Let $`U\subseteq V`$ be any sets of positive integers with $`|V|\le N`$. As in [the main statement](README.md#1-one-winning-direction), at each center $`z`$ modulo one we elect the least speed $`v`$ with $`vz`$ integral and count length $`2/(Nv)`$. Write $`M(U)`$ for the total when only $`U`$ competes, and $`M_V(U)`$ for the length won by members of $`U`$ when all of $`V`$ competes.

**Lemma.** Suppose $`M(U)\ge c>0`$. Take $`K=\lceil4/c\rceil`$. Then

```math
M_V(U)\ge \frac c4\left(\frac c{16}\right)^{4K+1}.
```

In particular $`M_V(U)=o(1)`$ if and only if $`M(U)=o(1)`$. The bound uses only the size restriction, with no covering or height hypothesis.

**Proof.** At a center won in $`U`$ by $`w`$, count the smaller competitors in $`V\setminus U`$ giving that center. Each has length greater than $`2/(Nw)`$ at this same center. Thus summing the competitor count with weight $`2/(Nw)`$ over the centers won in $`U`$ gives at most $`2|V\setminus U|/N\le2`$.

For each $`w\in U`$, let $`T_w`$ be the set of numerators $`n\bmod w`$ for which $`w`$ wins $`n/w`$ in $`U`$ and at most $`K`$ of these smaller competitors are present. Write $`t_w=\Pr(T_w)`$ for uniform $`n\bmod w`$. It follows that

```math
\frac2N\sum_{w\in U} t_w
  \ge c-2/K\ge c/2.
```

After restricting to $`t_w\ge c/8`$ this sum is still at least $`c/4`$.

Fix such a $`w`$, write $`T=T_w`$, $`t=t_w`$, and work with the conditional measure on $`T`$ for a moment. Each $`v\in V\setminus U`$ with $`v<w`$ is present precisely on the event

```math
D_v=\{w/\gcd(v,w)\mid n\}.
```

Use loads $`\Pr(D_v\mid T)`$ whose sum is at most $`K`$. Make a class out of each single event of load greater than $`1/2`$. For the rest, form successive classes greedily, starting a new class whenever adding the next load would exceed $`1/2`$. Consecutive classes in this second part have combined load greater than $`1/2`$. Pairing consecutive classes shows the total number of classes, including the singletons, is at most $`4K+1`$.

Every class has unconditional probability of avoidance at least $`t/2`$. Indeed in the second part the conditional union bound on $`T`$ gives this. For singletons in the first part use $`w/\gcd(v,w)\ge2`$. All avoidance events, including winning in $`U`$, are decreasing functions of the independent prime valuations of $`n`$ capped at the exponents in $`w`$. Thus their joint probability is at least the product of their probabilities. To see this, two decreasing functions of one ordered variable have nonnegative covariance by taking an independent copy and multiplying the two differences. Conditioning on the last variable and inducting proves the inequality for two decreasing functions of independent coordinates. Apply it repeatedly to indicators.

Since the chance of winning in $`U`$ is at least $`t`$, the chance of winning in $`V`$ is at least $`t(t/2)^{4K+1}`$. Sum with weight $`2/N`$ over the restricted $`w`$ to get the bound.
