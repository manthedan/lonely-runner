# THM_RETAINED_SIZE

[THM_RETAINED_SIZE](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_RETAINED_SAMPLE]. Theorem.** Fix $`A>0`$, $`N\ge4`$ an integer and any finite set $`V`$ of positive integer speeds. At $`j/v`$, $`j\in\mathbb Z`$, use the interval of length $`2/(Nv)`$ if its center is retained. Retention may depend on $`v`$ and $`\gcd(j,v)`$, must be nonincreasing under divisibility of that gcd, and may retain at most one label per center. Write $`\alpha_v`$ for its fraction modulo $`v`$, $`M=2\sum_v\alpha_v/N`$. Suppose $`M\le A`$. **No bound on $`|V|`$ is imposed.**

   For independent uniform $`t\in[0,1)`$, $`u\in[h,2h]`$, $`h>0`$, let $`X(t)`$ count retained intervals containing $`t`$, $`K`$ count retained intervals containing exactly one of $`t,t+u`$, always counting real lifts. Set

```math
y_v=\min(vh,2/N),\quad S_f=\sum_v \alpha_v y_v,\quad\gamma=1/10000.
```

Then

```math
2S_f\le\mathbb EK\le4S_f,\qquad
\mathbb E[K(K-1)]\ll_A S_f(S_f^\gamma+N^{-\gamma}). \tag{1}
```

In particular

```math
\Pr(X(t)>0)\ge M-O_A\big(M(M^\gamma+N^{-\gamma})\big). \tag{2}
```

2. **Step 2 [uses 1]. Inputs.** Use [Uniform Turnover, product estimate §3](../../archive/legacy/uniform-turnover/product.md#3-random-sublists), separating the pair bound from the sublist bound. In its notation $`C_{vw}`$ is the nonnegative coefficient

```math
N^{-2}(x_v x_w+x_w W(ab)q(R)1_{\mathcal P}),\qquad v\le w,
```

with $`x_v=Ny_v/2`$ and the other quantities defined in [the weighted estimate §§1–2](../../archive/legacy/uniform-turnover/weighted.md#2-a-bound-for-each-pair). Two properties are used.

   * For the retained changes, the contribution from labels $`v,w`$ to $`\mathbb E[K(K-1)]`$ is $`O(\alpha_v\alpha_w C_{vw})`$. Apply this bound to the sublist consisting of the one or two labels involved, with **the original masks held fixed**. Indeed membership and the corresponding change event of every retained interval remain identical. The bound includes $`v=w`$.
   * On any set $`U`$ of at most $`N`$ labels, writing $`s=\sum_{v\in U} y_v`$,

```math
\sum_{v\le w\in U} C_{vw}\ll s(s^\gamma+N^{-\gamma}).
```

This is the displayed deterministic sum before independent selection in the cited §3, covering also $`1<s\le2`$. The coefficients do not depend on $`U`$.

3. **Step 3 [uses 1].** Put $`B=\max(1,A/2)`$. Take $`N`$ independent draws, with probabilities $`\alpha_v/(BN)`$ for the labels and the remaining probability on a dummy of weight zero. Let $`U`$ be the set of distinct nondummy draws. For any $`v,w`$,

```math
\Pr(v,w\in U)\ge\frac{\alpha_v\alpha_w}{16B^2}.
```

Indeed each of two disjoint batches of $`r=\lfloor N/2\rfloor`$ draws includes $`v`$ with probability at least $`rp/(1+rp)`$ for $`p=\alpha_v/(BN)`$, using $`(1-p)^{-r}\ge1+rp`$. Since $`r/N\ge1/3`$ and $`\alpha_v/B\le1`$, this is at least $`\alpha_v/(4B)`$. Ask for $`v`$ in the first batch and $`w`$ in the second, allowing $`v=w`$.

4. **Step 4 [uses 1,3].** Let $`s'`$ sum the $`y_v`$ of the draws including repeats. Then $`s\le s'`$ and

```math
\mathbb Es'=S_f/B,\qquad
\mathbb E(s')^2\le (S_f/B)^2+2S_f/(BN)
```

by independence and $`y_v^2\le2y_v/N`$. Hölder gives $`\mathbb E s^{1+\gamma}\le(\mathbb Es')^{1-\gamma}(\mathbb E(s')^2)^\gamma\ll S_f(S_f^\gamma+N^{-\gamma})`$.

5. **Step 5 [uses 1–4].** Taking the expectation in the deterministic sum in Step 2 and using Step 3 bounds the factorial moment in (1) by the claimed expression. The first moment comes from two lengths $`\min(vu,2/N)`$ per unit fraction of retained centers. Finally take $`h=2/N`$. Then $`K\ge X(t)`$ almost surely, because none of the real intervals contains both locations. Here $`S_f=M`$ and $`\mathbb EX=M`$. The integer inequality $`1_{X>0}\ge X-X(X-1)/2`$ gives (2).
