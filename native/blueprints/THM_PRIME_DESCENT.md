# THM_PRIME_DESCENT

[THM_PRIME_DESCENT](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_RETURN_PROJECTION]. Take the sample, parameters $`h,W,A`$ and exclusions in [Prime Projection](THM_PRIME_PROJECTION.md) Step 1. Along its subsequence with $`P=h/(gA)`$ let $`\beta=[h/g]`$ and $`\alpha_0=[P]`$. Then $`1/3<\alpha_0<\beta\le1/2`$. For every sufficiently small fixed $`u>0`$, on a further subsequence there is a sample on $`V_g`$ and hence also on $`V`$ at

```math
1\le A'\le W',\qquad [A']>0,\qquad W'\lesssim P N^u,\qquad W'/A'\lesssim P.
```

In particular $`[W']<[h/g]`$. For $`W=h`$ this is a **strict drop of the multiplier exponent** with no character alternative. The quotient exponent need not drop strictly.

Step 2 [uses THM_PRIME_PROJECTION, THM_SMOOTH_RECORDS Steps 3–5]. Put $`Y=Nh/g`$ and $`R=P N^u,\ \alpha=[R]=\alpha_0+u`$. Take $`u<[A]/2`$ sufficiently small in the range of Transverse Spectrum Step 1 at $`\alpha,\beta`$. Fix

```math
0<\tau<\min(\alpha_0,1-\alpha_0-\beta)/100.
```

The reduced lists satisfy the progression exclusions there with some fixed $`\kappa>0`$ by diagonal selection, since multiplication by $`g`$ lifts any progression. For any fixed $`k`$ use Prime Projection at all exponents $`u/k`$, order roles $`z,x,y`$, and retain $`\gtrsim N^2R`$ records.

Step 3 [uses Step 2, THM_TRANSVERSE_SPECTRUM Step 14]. Apply Smooth Records Steps 3–4 with **all** first multipliers. Thus cut down to lists with pair gcd $`(x,y)\lesssim1`$ for every pair, and take a dyadic multiplier interval per role at lengths $`R_i\asymp_*R`$. Use smooth nonnegative majorants $`\psi_i`$ away from zero at these scales. Impose the two unit conditions $`(d,xy)=1`$ by independent colors as in Transverse Spectrum Step 14, taking one outcome retaining the lower bound. The kept products have primes disjoint from the two corresponding lists. We get

```math
\sum_d\sum_{b\mid d}\mu(b)
\int G_1(dt;R_1/d)\,G_2(bt;R_2/b)\,G_3(t;R_3)\,dt
\gtrsim R/N. \tag{1}
```

Here $`G_i`$ are the full sums in Transverse Spectrum Step 1, with nonnegative subpower coefficients. This is the original signed sum after expanding the divisor condition: the average lower bound follows by linearity, or by counting colored records, before choosing the coloring.

Step 4 [uses THM_SMOOTH_RECORDS Steps 5–15, Step 3]. Replace all three $`G_i`$ by their deterministic residuals in (1), retaining the lower bound. Indeed a term having any central factor saves a common power per $`d,b`$ for all sufficiently small $`u`$. If not, take $`u\to0`$ along a failing diagonal and absorb $`d,b`$ and the individual losses in subpowers. Use that proof with shifts $`(e_1,e_2,e_3)=(d,b,1)`$ and scales $`L_i=R_i/e_i`$. A central role $`i`$ uses $`q/(q,e_i)`$ at its original scale and selects $`q\mid e_i v_i`$ at the reduced fraction of the original time. In its Step 8 use both remaining scaled lists with unrestricted smooth majorants. Steps 9–14 require only subpower joint gcd of the scaled triple, $`\alpha_0<\beta`$, $`\alpha_0+\beta<1`$, and the progression exclusion for a remaining role. All hold, including when the central role is 1. Now take $`u`$ smaller than half the common saving and sum the $`\lesssim N^u`$ terms.

Step 5 [uses THM_TRANSVERSE_SPECTRUM Steps 4–11, Step 4]. Write $`U_i(t;L)`$ for the residuals, $`U_3(t)=U_3(t;R_3)`$. The part $`|U_3|\le N^\eta`$ has a power saving for some fixed $`\eta>0`$ independent of $`k`$. Here use the low-level proof of Transverse Spectrum with $`H_d=U_1(dt;R_1/d)`$. The modifications are exactly [Reduction (4),(6)–(8)](../../archive/legacy/product-residuals/reduction.md#2-central-envelopes-and-single-rows). For each $`b`$ the sum of the first omissions over $`d`$ divisible by $`b`$ has square integral $`\lesssim R/(Nb)`$ by (4) at $`bt`$ and scale $`R_1/b`$. Also $`\sum_d |H_d|`$ is bounded up to subpowers by the absolute multiplier sum plus that envelope at scale $`R_1`$. In Step 9 there the $`dt`$ target uses the same two bounds at scales $`\asymp_* R/N^u`$ with envelope perturbations by one mesh cell. The proof, including the assignment and moment bounds, is unchanged. In particular the low-level estimate was uniform at **fixed** total exponent $`u`$ before choosing $`k`$.

Step 6 [uses Steps 4–5]. Take $`k\to\infty`$ sufficiently slowly on the lower bounds. Every product $`d`$ is now subpower-smooth and $`d\asymp_* N^u`$. Keep every fixed derivative bound and all coefficient, coloring, scale and lower-bound losses subpower by choosing the diagonal late enough. On $`|U_3|\ge N^\eta`$ sort each absolute summand according as $`|U_2(bt;R_2/b)|`$ is at most $`|U_3|`$ or larger. For the first part bound using $`|U_3|^2`$ and divisor multiplicity per $`d`$. For the second group by $`b`$, use $`|U_2|^2`$, and put $`y=bt`$, $`a=d/b`$. Since $`\sum_b1/b\lesssim1`$, some one of the following choices gives (2) below:

```math
\begin{array}{c|c|c|c}
  i & H & D_0 & a\\ \hline
  3 & R_3 & N^u & d\\
  2 & R_2/b & \max(1,N^u/b) & d/b
\end{array}
```

More precisely, for $`\mathcal A`$ the distinct retained $`a\asymp_* D_0`$, $`S=H/D_0\asymp_*P`$, take $`\Phi`$ from Dilation Renewal with role 1, and all scales $`R_1/d`$ in this group. Then Haar invariance gives

```math
\int_{|U_i(y;H)|\ge N^\eta}|U_i(y;H)|^2
\sum_{a\in\mathcal A}\Phi(ay)\,dy\gtrsim H/N. \tag{2}
```

Step 7 [uses Step 6, THM_TRANSVERSE_SPECTRUM Step 4]. Keep a dyadic level of $`|U_i|`$ at $`A_0\gtrsim N^\eta`$ giving (2), capping $`A_0`$ at $`H`$ at cost of subpowers. On that event $`E`$, $`\gtrsim NA_0/H`$ hits in role $`i`$ survive one deletion at width $`\lesssim1/H`$. Writing $`\sigma_0=H/(NA_0^3)`$, (2) implies

```math
\int_E\sum_{a\in\mathcal A}\Phi(ay)\,dy\gtrsim\sigma_0 A_0.
```

Step 8 [uses THM_DILATION_RENEWAL, Step 7]. Apply Dilation Renewal at width parameter $`H`$, excess $`A_0`$, dilation scale $`D_0`$ and height $`h/g`$. Its power gaps follow from $`[H]\le\alpha<\beta\le1/2`$, and $`D_0^2\lesssim H`$ since $`u<\alpha/10`$. For its cutoff condition take the proof directly: $`\tau`$ is used only in Step 4 there for deterministic omission and the common central envelope. These require $`N^\tau/S`$ and $`(h/g) H N^{3\tau}/N`$ power small, both true by Step 2 regardless of $`\eta`$. The translated-progression exclusion follows from Step 2. We obtain $`A'\asymp_*A_0`$ at $`W'\lesssim H`$, with $`W'/A'\lesssim S\asymp_*P`$. This is a sample on a sublist of $`V_g`$. Adding labels cannot decrease the count after one deletion. Pull back by $`t\mapsto gt`$ for the original list, preserving the measure and center distinctions. This proves Step 1.
