# A sufficient condition for smaller cofactors

[Main results and proof index](README.md)

This observation is independent of the large-cofactor theorem. Its hypothesis depends on the tuple.

Let $`p`$ be prime and $`1<q<p`$. View $`C_p^2\oplus C_{pq}`$ as $`\mathbb F_p^3\oplus C_q`$ by the Chinese remainder theorem. Consider a tuple of $`n=(q+2)p-2`$ terms with projected labels $`y_i\in\mathbb F_p^3`$ and marks $`c_i\in C_q`$. Suppose that after multiplying all marks by one unit of $`C_q`$, they have integer lifts $`t_i`$ with

```math
\sum_i|t_i|<pq.
```

Then the tuple contains a nonempty zero sum.

Indeed all subset totals $`t(I)`$ belong to the interval $`[a,b]`$ from the sum of negative lifts to the sum of positive lifts. Fix $`u\in\{0,\dots,p-1\}`$. The integers $`v`$ with $`u+pv\in[a,b]`$ occupy at most $`q`$ consecutive positions. At most $`q-1`$ satisfy $`u+pv\not\equiv0\pmod q`$ because $`p`$ is invertible modulo $`q`$. Distinct such positions remain distinct modulo $`p`$ since $`q<p`$. Choose a monic polynomial $`F_u(v)`$ of degree $`q-1`$ over $`\mathbb F_p`$ vanishing at all these forbidden positions. For $`u=0`$ arrange $`F_0(0)\ne0`$, which is possible since position zero belongs to the interval and is allowed. Extra roots may be repeated or placed outside the required positions.

On Boolean subsets put $`u=t(I)\bmod p`$ in $`[0,p-1]`$ and $`v=(t(I)-u)/p`$. As $`\mathbb F_p`$-valued functions, $`u`$ has degree at most one and $`v`$ degree at most $`p`$, since $`v\equiv\binom{t(I)}p\pmod p`$ even for negative $`t(I)`$ by formal binomial series. Expand

```math
F_u(v)=v^{q-1}+\sum_{j=0}^{q-2} a_j(u)v^j.
```

Each $`a_j`$ has an interpolating polynomial of degree at most $`p-1`$, so the Boolean degree is at most $`(q-1)p`$. Multiplying by the zero-set indicator of the $`y`$ labels adds at most $`3(p-1)`$ degrees, leaving total at most $`n-1`$. Therefore its alternating sum over subsets vanishes. The empty subset contributes $`F_0(0)\ne0`$, so some nonempty zero set has $`q\mid t(I)`$, as desired.

The [finite check](criterion.py) constructs and evaluates these polynomials on every admissible interval for several small prime/cofactor pairs.
