# THM_ADJACENT_JITTER

[THM_ADJACENT_JITTER](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_MU_STAR_G2, OBJ_ADJACENT_JITTER]. Theorem.** There exists a stationary simple point process on the real line with intensity $`15/8`$, strictly less than unit gaps almost surely, and ordered factorial measure bounded above by $`(15/8)^2\,dx\,dy`$. Thus $`\mu_*\le15/8<2`$. Combined with THM_W23B_MU_STAR_GT_3Q, this construction alone gives

```math
3/2+10^{-8}\le\mu_*\le15/8.
```

The example uses a pair *upper bound*. Its pair density is not constant. [The complete positivity criterion](THM_CP_GAPS.md) gives a stronger upper bound from the older deterministic construction. The eight-bin example here works directly and needs no large certificate.

2. **Step 2 [uses 1].** Work first at intensity one. Let $`\epsilon_i`$ be independent fair signs for $`i\in\mathbb Z`$. Use eight bins $`[j/8,(j+1)/8)`$ with zero-based indices and vectors

```math
A=(1,1,1,0,0,-1,-1,-1),\qquad
B=(1,0,-1,1,-1,0,1,-1).
```

Conditional on the signs, draw independent $`U_i`$ with constant density

```math
(1+\epsilon_{i+1} A_j)(1+\epsilon_i B_j)
```

on bin $`j`$. These densities are nonnegative and integrate to one since $`\sum A=\sum B=A\cdot B=0`$. Each $`U_i`$ is marginally uniform. At lag $`h\ge2`$, $`U_i,U_{i+h}`$ are independent. For adjacent indices their joint density on bins $`(j,k)`$ is

```math
1+A_j B_k, \tag{1}
```

by averaging over the shared sign. In particular $`(j,k)=(0,7)`$ has density zero, so $`U_{i+1}-U_i<7/8`$ almost surely for every $`i`$.

3. **Step 3 [uses 2].** Add a common independent uniform phase $`S\in[0,1)`$, taking $`X_i=S+i+U_i`$. The integer stationarity of the sequence and uniform phase give real stationarity: after translation, reduce the phase modulo one and reindex by its integer carry, which leaves the conditional law of the sequence unchanged. There is one point per shifted cell and they are strictly ordered, locally finite, of intensity one and with gaps $`<15/8`$.

4. **Step 4 [uses 2,3].** Write $`f_h`$ for the density of $`U_h-U_0`$. The ordered factorial density at $`(x,x+r)`$, $`r>0`$, equals

```math
g(r)=\sum_{h\ge1}f_h(r-h).
```

Indeed for each fixed $`h`$, shift all pairs to the common distribution $`(U_0,U_h)`$ and sum the phase integrals over the real partition $`[i,i+1)`$. Changing the first coordinate by $`U_0`$ gives Lebesgue measure and leaves separation $`h+U_h-U_0`$. Nonnegative tests justify summation. The density at negative separation follows by symmetry.

5. **Step 5 [uses 2,4].** Put $`\Delta(t)=(1-|t|)_+`$. For $`h\ge2`$ we have $`f_h=\Delta`$. In $`f_1`$ the contribution of bin pair $`(j,k)`$ is (1) times $`\Delta(8t-(k-j))/8`$, by intersecting two intervals of width $`1/8`$. Thus $`f_1`$ is linear between consecutive eighths and

```math
f_1(m/8)=\Delta(m/8)+\frac18\sum_j A_j B_{j+m},\qquad
f_1(-m/8)=\Delta(m/8)+\frac18\sum_j B_j A_{j+m}.
```

Extend the vectors by zeros. In order $`m=0,\ldots,7`$, the two sums are

```math
(0,0,0,0,0,0,0,-1),\qquad
(0,1,1,1,0,0,-1,-1).
```

The first never exceeds zero, and the second never exceeds $`m`$. Including the vanishing endpoints gives $`f_1(t)\le\Delta(t)`$ for $`t\ge0`$ and $`f_1(t)\le1`$ for $`t\le0`$.

6. **Step 6 [uses 4,5].** On $`0<r<1`$ the only term is $`f_1(r-1)\le1`$. On $`r\ge1`$ the sum is bounded by $`\sum_{h\ge1}\Delta(r-h)=1`$. Compress all locations by $`8/15`$. The intensity becomes $`15/8`$ and the ordered factorial density gains the square of that factor. The bi-infinite point sequence has all gaps $`<1`$ almost surely, so every open unit interval contains a point. This proves Step 1 without any assertion about realizability by runner speeds.

7. **Step 7 [uses 2–6].** The [oracle](../oracle.py) checks the four bin laws, adjacent and separated joint probabilities over all sign choices, forbidden rises and all mesh values in the density comparison. Piecewise linearity proves the comparisons off the mesh.
