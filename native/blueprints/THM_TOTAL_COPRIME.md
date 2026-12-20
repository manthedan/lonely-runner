# [THM_TOTAL_COPRIME](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [total coprime criterion]. Let $`V_n\subset[1,5n/2]`$ consist of distinct integers with $`|V_n|\le n+o(n)`$ and $`p_n(V_n)=o(1)`$. If for every fixed odd squarefree $`d`$

```math
\limsup_n n^{-1}\#\{v\in V_n:(v,d)=1\}\le\varphi(d)/d, \tag{1}
```

then $`\min_{j=1,2}|V_n\triangle j[1,n]|=o(n)`$. These tests concern total counts over the entire list and are one-sided.

More precisely, in any Case 1 weak limit $`f`$, put

```math
M(s)=\int_0^{5/2} f(x,s)\,dx,\qquad
Q(r)=\frac{\int_{(r,s)=1}M(s)\,dm(s)}{\rho(r)},\qquad \rho(r)=m\{s:(r,s)=1\},
```

where $`m`$ is profinite Haar probability and $`\rho>0`$ a.e. For some $`\delta>0`$ and open interval $`I`$ compactly inside $`(7/4,2)`$ or $`(2,9/4)`$ there is positive omitted mass on odd marks, and

```math
Q(r)>1+\delta
  \quad\text{for a.e. odd }r\text{ with }\int_I(1-f(x,r))dx>0. \tag{2}
```

The interval and $`\delta`$ here may depend on the profile.

Step 2 [lift]. For any such interval sample omitted odd $`q`$ at scale $`q/n\in I`$, assigning mass $`1/n`$ each. The joint limit of $`q/n,q,\rho(q),|V_n^*(q)|/n`$, where $`V_n^*(q)`$ denotes speeds coprime to $`q`$, is the omitted measure $`(1-f)\,dx\,dm`$ restricted to this cell, with the last two entries $`\rho(r),\rho(r) Q(r)`$. Indeed restrict coprimality to primes through $`P`$. The values of the last two coordinates are then constant by residue class there and converge by weak convergence. Removing the cutoff has mean error $`O(1/P)`$ uniformly by counting multiples in the denominator slot and also in the speed slot for the last coordinate. The limiting integrals satisfy the same bound.

Step 3 [departures, uses THM_HIDDEN_HOLES Steps 5 and 7]. Suppose (2) fails. At every point $`y`$ in the relative essential support of odd omissions in either band, including an approach to 2 from one side, we can extract omitted odd $`q`$ on that side with $`q/n\to y`$ and

```math
|V_n^*(q)|\le(1+o(1))n\rho(q),\qquad J_q=o(n\rho(q)). \tag{3}
```

Use compactly contained intervals shrinking to $`y`$ with positive odd omission mass. At each fixed stage with target error $`\xi>0`$, failure of (2) gives a positive fraction of candidates in the limit with $`Q<1+\xi`$ and $`\rho>c`$ for some $`c>0`$ depending on the stage. Step 2 transfers this open test. The shifted failures $`J_q`$ of THM_RIGHT_CONTACT have total $`o(n^2)`$, and on the left the same holds for midpoint failures with $`(q,v)=1`$ in THM_HIDDEN_HOLES (4). Thus both losses can be taken to be $`o(n\rho(q))`$. For the midpoint count on the left we may use $`q,v\in(5n/4,2n)`$, $`q\equiv v\bmod4`$, as in that proof. Take $`n`$ large after fixing each stage. Every $`o(n)`$ global exception below can be made $`o(n\rho(q))`$ this way, using the given limit $`f`$ throughout.

Step 4 [left signed budget]. At a left departure the signed counts $`z(h)=\#\{w\in\pm V_n:w\equiv h\bmod q\}`$ satisfy $`z(h)\ge1`$ at almost all coprime $`0<h<q/2`$, with at most $`J_q`$ exceptions by the unshifted test. Indeed $`q<2n`$ and $`q`$ has no multiple in $`V_n`$. Thus

```math
\sum_{\substack{0<h<q/2\$h,q)=1}}(z(h)-1)_+
  \le |V_n^*(q)|-\varphi(q)/2+J_q
  \le ((2-y)/2+o(1))n\rho(q). \tag{4}
```

We use $`\#\{h\in nJ:(h,q)=1\}=n|J|\rho(q)+O(2^{\omega(q)})`$ for intervals, and half the main term with the same error for even $`h`$ since $`q`$ is odd.

Step 5 [positive widths]. A left approach to 2 contradicts (4). By THM_TWO_SIDED_NEAR_UNIT_SAT, for some $`\lambda,\eta>0`$ small, all but $`o(n)`$ labels within $`3\lambda n`$ of $`2n`$ with $`\rho>1-\eta`$ belong to the list. There are $`\gg_{\lambda,\eta} n\rho(q)`$ even $`h\in(\lambda n,2\lambda n)`$ coprime to $`q`$ with both $`q\pm h`$ of this type. To see this, avoid $`h\equiv\pm q`$ at all odd primes through a large fixed $`P`$ not dividing $`q`$. The count is

```math
H=\tfrac12\lambda n\rho(q)\prod_{\substack{2<p\le P\\p\nmid q}}(1-2/p)
  +O_P(2^{\omega(q)}).
```

For a further prime $`p>P`$ not dividing $`q`$ each additional specified residue costs $`H/p+O_P(2^{\omega(q)})`$ by inclusion-exclusion. Thus the summed reciprocal losses of $`q\pm h`$ cost at most $`2H/P+O_P(2^{\omega(q)}\log n)`$ on this set. Take $`P`$ large relative to $`\eta`$ and use $`2^{\omega(q)}=n^{o(1)}`$. Both present speeds give $`z(h)\ge2`$, impossible by (4) at $`y=2`$.

Hence the left odd saturation width is positive. A right approach to 2 is then impossible by the coprime calculation in THM_COMMON_SIEVE Steps 6–7 for this individual $`q`$. In detail the number of negative remainders on units is $`O(J_q+D\rho(q)+2^{\omega(q)})`$ with $`D=q-2n=o(n)`$, and their signed total is $`|V_n^*(q)|-\varphi(q)/2`$. Thus absolute remainders sum to $`o(n\rho(q))`$. For even coprime $`h`$ on a sufficiently small fixed interval $`(\lambda n,2\lambda n)`$, the three odd labels $`q-h,q-2h,q-4h`$ are present off $`o(n\rho(q))`$ exceptions by left saturation. The zero remainders at $`2h,4h`$ force both missing off these errors, contrary to the pure test at $`2h`$ (take $`4\lambda<1/4`$). All exceptions use Step 3.

Step 6 [new disjoint charges]. Let $`a,b`$ be the left and right odd saturation widths, capped at $`1/4`$. Suppose $`a<b`$. At the left endpoint $`y=2-a`$ take (3) and fix

```math
2a<T<\min(a+b,y-5/4,1/2).
```

For even $`h\le Tn`$ coprime to $`q`$, $`q+h`$ belongs to the saturated strip up to endpoint errors. More precisely on $`h>\tau n`$ use any fixed sufficiently small $`\tau>0`$ and interval convergence. Smaller $`h`$ cost $`O(\tau n\rho(q)+2^{\omega(q)})`$. Let $`\tau\downarrow0`$ on the diagonal. Write $`S_h=1_{h\in V_n}`$, $`R_h=1_{q-h\in V_n}`$. Since $`z(h)\ge S_h+R_h+1_{q+h\in V_n}`$, (4) gives

```math
\sum_{\substack{0<h\le Tn\\ 2\mid h,\ (h,q)=1}}(S_h+R_h)
  \le (a/2+o(1))n\rho(q).
```

For such $`h\le Tn/2`$, the pure test at $`h`$ and the midpoint test with $`v=q-2h`$ imply

```math
S_h+S_{2h}\ge1,\qquad S_h+R_h+R_{2h}\ge1 \tag{5}
```

off $`o(n\rho(q))`$ exceptions. Indeed $`h/n<1/4`$, $`v/n>5/4`$, $`(q,v)=1`$ and $`v\equiv q\bmod4`$. Every present input pays one $`S_h`$. For absent inputs the pairs $`\{h,2h\}`$ are disjoint by the first inequality in (5), and each pays at least one $`R`$ by the second. Thus the same sum is at least $`(T/4-o(1))n\rho(q)`$, impossible. This count acts on actual presences before taking averages.

Step 7 [right endpoint]. Thus $`a\ge b`$. If $`b<1/4`$, take (3) at $`2+b`$ and apply THM_COMMON_SIEVE (3) with $`L=2D`$. After dividing by $`n\rho(q)`$ the reflected cost tends to zero by saturation as in Step 6, while the terminal cost is at most $`(b-1/6)_++o(1)`$ by the coprime interval count on $`[n-D,5n/6]`$. Even coprime inputs through $`D`$ with odd 2-adic valuation have count $`(b/3+o(1))n\rho(q)`$ by first using fixed valuations then letting the cutoff grow. The disjoint pure pairs at those inputs force at least this many even coprime speeds through $`2D`$ up to $`o(n\rho(q))`$. This contradicts $`b/3>(b-1/6)_+`$. Consequently the entire odd strip $`(7/4,9/4)`$ is saturated, impossible by THM_HIDDEN_HOLES Steps 9–11. This proves (2).

Step 8 [conclusion]. Under (1), for a.e. odd $`r`$, take $`d`$ the product of its prime divisors through $`P`$. The integral of $`M`$ over marks coprime to $`d`$ is at most $`\varphi(d)/d`$ by cylinder convergence. Letting $`P\to\infty`$ gives $`Q(r)\le1`$, contradicting (2). Now THM_CASE2_ALL_HEIGHT gives the claimed grids by compactness.

Step 9 [finite robust test]. There are absolute $`D,A,n_0\ge1,\eta,\kappa>0`$. For $`n\ge n_0`$, allow arbitrary heights and $`|V|\le(1+\eta)n`$ provided all but $`\eta n`$ speeds lie in one translated progression of step $`g`$ with at most $`(5/2+\eta)n`$ terms. Write $`W=\{1\le w\le 5n/2:gw\in V\}`$. Suppose for odd squarefree $`d\le D`$,

```math
\#\{w\in W:(w,d)=1\}\le n\varphi(d)/d+\eta n.
```

For $`r=\min_{j=1,2}|jg[1,n-1]\setminus V|`$ we have

```math
p_n(V)\ \ge\ \kappa n^{-2}
[r-\log^*n-A(1+(|V|-n)_+)]_+^2.
```

Indeed repeat THM_LOW_RESIDUE Steps 2 and 5 with $`D\to\infty`$, padding to $`3n`$ terms to apply the translation lemma and cutting at $`5n/2`$ after division. Only $`o(n)`$ speeds are lost. The resulting $`W`$ satisfies (1), so $`r=o(n)`$ along a violating sequence. Apply THM_QUADRATIC_ISOLATION to the original sets with the minimizing dilation.

Step 10 [checks]. The departure_pairs oracle checks 12,300 admissible dyadic words, 170 equalities and 2,000 finite lifts. The coprime_traces oracle checks 18,080 truncated coprime counts and 372 system tail bounds, including both grid types.
