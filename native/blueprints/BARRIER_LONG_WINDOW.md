# [BARRIER_LONG_WINDOW](../claims.jsonl) — repeated intervals in the first even period

AI-assisted proof for independent review.

1. **Step 1 [claim].** Set $`N=49`$. For every positive integer $`M`$ there are lists of arbitrarily large maximum speed with $`48`$ pairwise coprime distinct positive speeds, one even speed $`e`$ divisible by $`M`$, all other speeds odd and congruent to $`1\bmod M`$. None of the times $`t=1/2\pm x/(Ne)`$ with $`1\le x\le N-1`$ clears this list at $`1/N`$. Unsigned clearance is at least $`1/45`$.

2. **Step 2 [motivation].** For a real slope $`\lambda>0`$, the condition $`\|\lambda x/N-1/2\|<1/N`$ on positive $`x`$ has open intervals

```math
g\Big(\frac{kN-2}{N-2},\frac{kN+2}{N-2}\Big),
  \qquad g=\frac{N-2}{2\lambda},\quad k=1,3,5,\ldots
```

   Starting at one, $`47`$ first intervals alone cannot reach $`48`$ because $`(51/47)^{47}<48`$. Repeated intervals change this conclusion.

3. **Step 3 [construction, uses 2].** Initialize $`X=1`$, $`D=10^6`$. Repeat $`47`$ times. Take $`g=\lfloor DX-1\rfloor/D`$, append the intervals above through $`k=47`$, then in increasing left-endpoint order replace $`X`$ by the larger of $`X`$ and each right endpoint whenever the corresponding left endpoint is strictly below $`X`$. Keep the previous intervals as well. The slopes $`\lambda_i=47/(2g_i)`$ are distinct, positive and less than $`24`$.

4. **Step 4 [certificate, uses 3].** The [oracle](../oracle.py) function `verify_long_window` repeats the final scan from $`X=1`$. There are 58 strict extensions, including 11 from $`k>1`$. Each extending interval overlaps the former right endpoint from the left by at least $`10^{-6}`$ and the final endpoint is $`73013853/1468750>48`$. The smallest slope exceeds $`1/2`$. Increasing all slopes by $`1/e`$ for $`e\ge 10^9`$ shrinks the endpoints by a factor $`\lambda_i/(\lambda_i+1/e)`$. The left endpoints only decrease, and each extending right endpoint decreases by less than $`100/e`$. This preserves coverage of the closed interval $`[1,48]`$.

5. **Step 5 [uses 3–4].** Take a common denominator $`B`$ of the slopes and write $`\lambda_i=a_i/B`$. Take $`G\ge10^9`$ any multiple of $`4MB`$ and of every $`|a_i-a_j|`$ with $`i\ne j`$. Put

```math
e=GB,\qquad u_i=Ga_i+1.
```

   Every prime dividing $`e`$ divides $`G`$. A common prime of two odd labels would divide $`G(a_i-a_j)`$, hence $`G`$, impossible. Since $`u_i/e=\lambda_i+1/e`$, Steps 2–4 give the desired failure at both signs. Finally at $`t=1/4+1/(45e)`$ the even distance is $`1/45`$, and the odd phases belong to $`(1/4,1/4+24/45)`$. This proves Step 1.
