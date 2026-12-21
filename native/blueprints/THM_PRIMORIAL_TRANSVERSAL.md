# [THM_PRIMORIAL_TRANSVERSAL](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [sharp conditional projection]. Fix $`0<\delta<1,\ \epsilon>0`$, and $`k\ge1`$. Let $`P\to\infty`$, $`G=\prod_{p>P}\mathbb Z_p`$, with normalized Haar $`m`$. Fix slopes $`a_i\in G`$ with all pairwise differences units. For measurable $`A\subset G,\ m(A)\ge\delta`$, sample $`r`$ uniformly in $`A`$ and $`s`$ independently Haar. Write $`x_i=s+a_i r`$. Call a pair good if $`(r,s)=1`$ at every place. For $`1+\epsilon\le L<\infty`$ let $`d_L(A)`$ be one minus the maximum mass of a density $`0\le w\le L`$ relative to this sampling, supported on good pairs, whose projections at every $`x_i`$ are dominated by $`m`$.

For $`0<b<1`$, let $`Y_P(b)`$ be the least prime $`Y>P`$ with $`\prod_{P<p\le Y}(1-1/p)\le1-b`$. Uniformly in the slopes and capacity,

```math
\sup_{m(A)\ge\delta} d_L(A)
  =\exp(-(1+o(1))Y),\qquad
Y=Y_P\big(\delta(1-1/L)\big)=P^{1/(1-\delta(1-1/L))+o(1)}. \tag{1}
```

Thus exact Haar projection on every output can fail even on dense sets of steps. The sharp lost mass is controlled by the first primes reaching a specified proportion.

Step 2 [dual]. For measurable $`f_i:G\to[0,1]`$ put

```math
T=\sum_i f_i(x_i)-1,\qquad \theta=1-\sum_i\int f_i\,dm,\qquad
H=\mathbb E[1_{\mathrm{good}} T_-],\quad N=\mathbb E[1_{\mathrm{bad}} T_-].
```

Here $`T_-=\max(0,-T)`$. Then $`d_L(A)=\sup_f(\theta-LH)`$. To see it, impose the projection bounds first only on cylinders at a fixed finite quotient, partitioning the good input pairs by all their projected cells. Ordinary finite linear programming has supplies bounded by $`L`$ times the corresponding probabilities. Its minimum covering cost is $`\sum_i\int f_i + L H`$, since a cell's uncovered price is $`(1-\sum_i f_i)_+`$ and projection prices may be clipped to $`[0,1]`$. Realize each finite flow by a constant density per cell on good pairs. Weak-star compactness of the bounded densities and nested finite quotients gives the full optimum, since cylinder inequalities imply domination. The reverse bound follows by integrating against any feasible $`w`$.

Step 3 [uniform Fourier separation]. With $`e_i=f_i-\int f_i`$, $`D=\sum_i\|e_i\|_1`$, consider the map $`Ue=\sum_i e_i(x_i)`$ on vectors of mean-zero functions, initially in $`L^2`$. Then $`\|Ue\|_2\gg_{\delta,k}\|e\|_2`$. Indeed expand in the $`s`$ coordinate. At each nontrivial character $`\chi`$, the ratios of distinct characters $`\chi(a_i r)`$ have order $`>P`$ by the unit assumption. For any such list $`\chi_i`$ and coefficients $`c_i`$,

```math
\int_A |\sum_i c_i\chi_i(r)|^2\,dm(r)
  \gg_{\delta,k}\sum_i|c_i|^2. \tag{2}
```

For induction omit a smallest coefficient $`c_k`$. There is $`h`$ with $`m(A\cap(A-h))\ge\delta^2/2`$ and $`|\chi_i(h)-\chi_k(h)|\ge\delta^2/(8k)`$ for all $`i<k`$. Indeed mean intersection is $`\ge\delta^2`$ and the excluded arcs together have measure $`<\delta^2/2`$ for large $`P`$ by equally spaced roots. On this intersection subtract $`\chi_k(h)`$ times the original sum from its translate. The resulting squared integral is at most four times the original, and the induction hypothesis with density $`\delta^2/2`$ applies. The one-character case is immediate.

Step 4 [smoothing]. Write $`U^*U=I+K`$. Every off-diagonal term is convolution by a density $`\le1/\delta`$ because $`a_i-a_j`$ is a unit. Thus $`K`$ maps $`L^1`$ to $`L^\infty`$ with norm $`O_{\delta,k}(1)`$. For $`g=U^*Ue`$, $`\|g\|_1\le k\|Ue\|_1`$ by conditioning. Since $`(I+K)Ke=Kg`$, (2) gives $`\|Ke\|_2\ll_{\delta,k}\|Kg\|_2\ll_{\delta,k}\|g\|_1`$. This proves

```math
D\ll_{\delta,k}\|Ue\|_1\le 2\|T\|_1.
```

It suffices to treat $`\theta\ge LH`$. Then $`\theta\le H+N`$ and $`\|T\|_1\le2(H+N)`$.

Step 5 [conditional prices]. Put $`\eta=(\log P)^{-2}`$, $`\tau=P^{-1/3}`$, $`\gamma=1-1/L-\eta`$, $`b(x)=\Pr_r((r,x)\ne1)`$ and

```math
B=\{b>\tau\},\qquad W=\{b>\gamma\},\qquad
R=\gamma/(1-\gamma).
```

Here $`r`$ has its law on $`A`$. Each $`x_i`$ is Haar independent of $`r`$. A pair is bad exactly when $`(r,x_i)\ne1`$ for any particular $`i`$. Thus $`u=\int b\le1/(\delta P)`$ for integer $`P`$, by summing $`\Pr(p\mid r)/p`$, and $`m(B)\le u/\tau`$. Use integer cutoffs throughout, equivalently replacing $`P`$ by its floor.

Step 6 [uses 4–5]. Since $`T=\sum_i e_i(x_i)-\theta`$,

```math
N\le \theta u+\sum_i\int b(e_i)_-
  \le\theta u+\tau D+k m(W)+R\left(H+\frac{k(k+1)}{2\delta}m(B)(\theta+D)\right). \tag{3}
```

Indeed on $`B\setminus W`$ use $`b\le R(1-b)`$, converting each debit to its integral on good pairs with $`x_i\in B`$. There $`(e_i)_-\le T_-+\sum_{j\ne i}|e_j|`$. Joint laws of $`x_i,x_j`$ for $`i\ne j`$ have density at most $`1/\delta`$ by the invertible two-by-two map, so the last sum costs at most $`(k-1)m(B)D/\delta`$ after summing over $`i`$. In counting $`T_-`$ more than once, charge each extra copy to a pair $`x_i,x_j\in B`$. On that intersection integrate $`\theta+\sum_l|e_l|`$, using one of $`i,j`$ different from $`l`$ for each summand. Each pair costs at most $`m(B)(\theta+D)/\delta`$.

Step 7 [absorption]. We have $`R\le1/\eta`$ and $`H\le(H+N)/L`$. By (3),

```math
H+N\le k m(W)+ \left(\frac{1}{1+L\eta}+o(\eta)\right)(H+N),
```

since $`\tau+u+u/(\eta\tau)=o(\eta)`$. Hence $`d_L(A)\ll_{\delta,k}m(W)/\eta`$.

Step 8 [sharp tail]. Write $`w_p=-\log(1-1/p)`$ and $`b_*=\delta(1-1/L)`$. On $`W`$, $`\sum_{p>P,p\mid x} w_p\ge-\log(1-b_*+\delta\eta)`$, because Haar probability of a common prime with $`x`$ is at least $`m(A)b(x)`$. This threshold differs from $`\sum_{P<p\le Y}w_p`$ by $`O_\delta(\eta+1/Y)`$. By the [Mertens product](../../archive/legacy/primitive-matching/matching-stability.md#6-the-elementary-product-estimate), $`Y`$ has the power in (1) and $`Y/P\to\infty`$ uniformly. At $`\lambda=Y\log Y`$ the log moment under Haar is

```math
\sum_{p>P}\log(1+(e^{\lambda w_p}-1)/p)
  \le\lambda\sum_{P<p\le Y}w_p-\sum_{P<p\le Y}\log p+o(Y).
```

For $`p\le Y`$ use $`\lambda w_p\ge\log p`$ at a cost at most $`\log2`$ each. Up to $`2Y`$ the remaining terms are bounded each by an absolute constant. Beyond $`2Y`$ the total is $`O(\lambda Y^{1/2}\sum_{p>2Y} p^{-2})=o(Y)`$. By the prime number theorem the log prime sum is $`(1+o(1))Y`$. Exponential Markov gives the upper half of (1), since $`\lambda\eta=o(Y)`$.

Step 9 [sharp obstruction]. Put $`Y'=Y_P(\min(\delta,b_*+\delta\eta))`$. Then $`Y\le Y'\le(1+o(1))Y`$ because each fixed relative interval $`(Y,(1+c)Y]`$ contributes $`\gg_c1/\log Y`$ by the prime number theorem. Take $`A`$ to be the union of all $`pG`$ for $`P<p\le Y'`$, extending arbitrarily to measure $`\delta`$ if necessary. On $`x`$ divisible by the whole product, $`b(x)\ge\min(1,1-1/L+\eta)`$. Every feasible flow on any output has density there at most $`L(1-b(x))\le 1-\eta`$. The missed mass is at least $`\eta\prod_{P<p\le Y'}1/p=\exp(-(1+o(1))Y)`$.

Step 10 [uses THM_ALL_RAYS Steps 8–9]. Freeze the real and primitive low-prime inputs of an almost-cover frame, almost everywhere. Designate one primitive direction as pivot and write $`r`$ for its high-prime input, completing by an integral unimodular coordinate $`s`$. If the pivot activation is strictly below one on an $`r`$-set of measure at least $`\delta`$, the sum of the other ray activation means under **unrestricted** Haar at the high places is at least

```math
1-\exp(-(1+o(1))Y_P(\delta)).
```

Indeed take $`A`$ to be this set, and $`L=\eta^{-2}`$. Pair determinants are bounded by $`2C`$, hence each remaining primitive input is a unit multiple of some $`s+a_i r`$ and all differences are units. The number of directions is bounded in terms of $`C`$ by THM_PROJECTIVE_MARGINAL Step 5. On good pairs the other activations sum to at least one by the all-rays disjunction, so $`H=0`$. Apply Step 2 and (1), noting $`Y=(1+o(1))Y_P(\delta)`$ by the same comparison as Step 9. With no remaining rays the premise is impossible. The loss is sharp for this conditional sum test by taking $`A`$ exactly the union through $`Y_P(\delta)`$ and one remaining activation equal to one except on multiples of that product.

Step 11 [checks]. The transversal_flows oracle certifies 2,310 exact capped bipartite flows by matching primal and dual costs. Conditional single-row losses attain the deficit on 2,093 and are strictly smaller on 217. The transversal_charges oracle tests 180 finite systems with 6,708 double-exception incidences, 471 exceptional residues and 16 positive dual defects.
