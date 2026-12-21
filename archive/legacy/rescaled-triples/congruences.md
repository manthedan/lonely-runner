# Pair congruences

[Main results and proof index](README.md)

Use the [assumptions of the theorem](README.md), with $`H_*=\exp((\log N)^{1/2000})`$. We may divide all $`w`$ and scores by a fixed absolute constant. Do this once so every pair has weight at most one and the bounds below hold with the stated normalization.

## 1. Residues of the numerators

Fix a participating pair $`y,z`$ and let $`L=\max(y,z)/\gcd(y,z)\ge N^{1+\epsilon}`$. Sample time on $`[0,J]`$ for any positive integer $`J`$, since all scores and central equations are invariant under integral translation. For $`q\mid J`$, conditional on the two hits, $`(n_y,n_z)`$ modulo $`q`$ has total variation distance $`O(qN/L)`$ from uniform if $`q\le N^{\epsilon/2}`$.

Indeed $`t/q`$ is uniform modulo one. Prescribed residues mean the phases at $`t/q`$ lie in prescribed arcs of lengths $`2/(qN)`$. For any two arcs of equal length $`\rho`$, their joint probability is $`\rho^2+O(\rho/L)`$. After cancelling the common factor, condition on the phase of the larger speed. The other phase then lies on an equally spaced grid of $`L`$ points. Thus the pair of hits has probability $`4/N^2+O(1/(NL))`$. Summing errors over the $`q^2`$ pairs of residues proves the assertion.

For any fixed slope $`a_y/a_z=b/c`$ in lowest terms, the central equation and primitivity force

```math
|a_x|\mid b n_y+c n_z.
```

Thus at this pair and slope the weight with $`u\mid a_x`$ is at most $`1/u`$ for each $`u\le H_*`$, by choosing $`J`$ divisible by $`u`$ and using the pointwise pair bound. In fact the linear form on the residues is primitive. The error $`O(uN/L)`$ is $`o(1/u)`$, and the normalizing constant was chosen with slack.

For the same reason if $`U\to\infty`$, $`U=O(\log H_*)`$, the weight with $`\log|a_x|`$ in any interval of length $`U^{1/5}`$ inside $`[\sqrt U/2,2U]`$ at this fixed slope is $`o(1)`$. Use the [divisor estimate](../local-coordinates/window.md) with $`T=U`$. Its proof only needs joint divisibility probabilities for moduli up to $`\exp(O(U^2))`$, apart from the treatment of prime powers. Apply it to $`b n_y+c n_z`$, choosing $`J`$ a common multiple of all the tested moduli. Truncate each prime power calculation at $`\log p^k\ge 3U`$ on first crossing. For an interval $`I`$ we can restrict even the Bernoulli comparison to primes $`\le\exp(\sup I)\le\exp(2U)`$, since larger primes cannot occur in a witnessing divisor. The bound for the reciprocal sum only decreases on truncation. If any such power divides the linear form, the total probability is $`O(e^{-U})+N^{-\epsilon+o(1)}`$ by a union bound. The other errors in the proof, even after multiplying by the $`\exp(O(U^2))`$ terms in inclusion-exclusion, are $`N^{-\epsilon+o(1)}`$. This proves the assertion, including a possible zero of the linear form.

## 2. Vector identities

Suppose a subfamily has nonzero rational vectors $`V_i`$ assigned individually to the labels, with $`\sum_i a_i V_i=0`$ on each edge. At each prime define

```math
s_i(p)=\min_r v_p((V_i)_r),\quad
k_i(p)=\left(\min_{j\ne i}s_j(p)-s_i(p)\right)_+,\quad
C_i=|a_i|\prod_p p^{-k_i(p)}.
```

The vector equation gives $`v_p(a_i)\ge k_i(p)`$, so $`C_i`$ is integral.

**Claim.** At each fixed pair $`y,z`$ in the other two positions,

```math
\sum_{x:u\mid C_x} w(x,y,z)\le1/u. \tag{1}
```

For each $`p`$ put $`r=\min(s_y,s_z)`$. Some coordinate of

```math
p^{-r}(V_y n_z-V_z n_y)
```

is a linear form in the numerators with integral $`p`$-adic coefficients and at least one unit. On a contributing hit the minimum valuation of this vector is at least $`v_p(C_x)`$. Indeed multiplying $`V_y n_z-V_z n_y`$ by either $`a_y`$ or $`a_z`$ gives, up to sign, $`a_x`$ times another such difference involving $`x`$, by the two equations. Each latter difference has valuation at least $`\min(s_x,r)`$. If $`p\mid a_x`$, one of $`a_y,a_z`$ is a unit. This proves the valuation claim.

For $`u\mid C_x`$ these forms impose one primitive congruence at each prime power dividing $`u`$. Their density modulo $`u`$ is $`1/u`$ by the Chinese remainder theorem. They use only $`y,z`$ and their assigned vectors. Now (1) follows from §1 and the pointwise cap without fixing any slope.
