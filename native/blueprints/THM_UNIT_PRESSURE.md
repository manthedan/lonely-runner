# [THM_UNIT_PRESSURE](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [phase boundary]. Suppose $`2<C<3`$, $`V_n\subset[1,Cn]`$, $`|V_n|\le n+o(n)`$, $`p_n(V_n)\to0`$, and the weak limit $`f`$ is in Case 1. Put

```math
a=(3-C)/3,\quad L=\log(2/a),\qquad \rho(s)=\prod_{p\mid s}(1-1/p).
```

For some absolute $`c>0`$, apart from $`o(n)`$ integers, **every** $`q`$ meeting one of the following tests belongs to $`V_n`$.

```math
\begin{array}{c|c}
  a/6\le 2-q/n\le a+ca/L & \rho(q)>1-ca/L\\
  0\le 2-q/n\le a & \rho(q)>1-ca/L^2\\
  0\le q/n-2\le ca/L^3 & \rho(q)>1-ca/L^3
\end{array} \tag{1}
```

Thus at every conductor a rough omitted denominator below $`2n`$ approaching $`2`$ is excluded on the entire scale until the first possible third multiple in the middle test. No dependence on the original saturation parameters enters (1).

In particular when the profile factors through any product of $`p`$-adic groups with positive unit density, including every finite conductor, the maximal common unit full left width $`e`$ must satisfy $`e>a`$. Indeed a Haar point there having unit entries at the indicated places lifts with positive probability to a mark satisfying either left threshold, by requiring units at finitely many further primes and bounding the mean reciprocal loss on the tail. Fullness on integer samples passes to every such open position interval on the corresponding marks. For this passage one can truncate the product defining $`\rho`$ at a fixed prime cutoff, apply weak convergence on cylinders there, and control the mean tail by $`O(\sum_{p>P}p^{-2})`$ in both the integer and Haar models, testing thresholds strictly inside the permitted range.

Step 2 [finite pressure]. Take odd $`q=2n-D`$ omitted, $`0<D\le an`$. Use $`0<u<q/2`$ coprime to $`q`$, $`z(u)=\#\{w\in\pm V_n:w\equiv u\bmod q\}`$, $`P_u=(z(u)-1)_+`$ and

```math
S_u=1_{u\in V_n},\quad R_u=1_{q-u\in V_n},\quad T_u=1_{q+u\in V_n}.
```

Then $`P_u\ge S_u+R_u+T_u-1`$. Write $`J`$ for the number of these residues with $`z=0`$, and $`V_n^*(q)`$ for speeds coprime to $`q`$. Since a coprime speed contributes exactly once,

```math
\sum_u P_u=|V_n^*(q)|-\varphi(q)/2+J.
```

At $`1\le h<D`$, $`(h,q)=1`$, use

```math
S_h=0\implies S_{2h}=1,\quad R_h+R_{2h}\ge1,\quad T_h+T_{2h}\ge1, \tag{2}
```

where all three conditions are conclusions of the implication. For odd $`h`$ also put $`x_\pm=(q\pm h)/2`$ and use

```math
S_{x_-}+R_h\ge1,\qquad S_{x_+}+T_h\ge1. \tag{3}
```

Let $`B`$ count inputs where any prescribed condition fails. Subscripts $`x_+>q/2`$ use the same indicator of membership.

Step 3 [odd payments]. Each odd $`h`$ outside these failures costs one unit of $`P`$. When $`S_h=0`$, (2) gives $`P_h+P_{2h}\ge1`$. When $`S_h=1`$, (3) and $`z(x_-)\ge S_{x_-}+S_{x_+}`$ give $`P_h+P_{x_-}\ge1`$. The labels $`h,2h,x_-`$ in these comparisons are disjoint over all odd $`h`$. Indeed $`2h<2D<(1-a)n<x_-`$, and $`x_-`$ is injective. No multiple of four below $`2D`$ has been used.

Step 4 [the other payments]. On inputs $`4\mid h<D`$ satisfying (2) with $`S_h=0`$, pair $`h`$ with $`2h`$. The pairs are disjoint since $`S_{2h}=1`$. Then

```math
P_h+P_{2h}\ \ge\ (R_h+T_h+R_{2h}+T_{2h})/2
```

by (2). Each remaining unpaired good input with $`4\mid h<D`$ pays $`P_h\ge R_h+T_h`$. Thus, omitting all failures at cost at most $`B`$ and counting odd units by inclusion-exclusion,

```math
|V_n^*(q)|-n\rho(q)+J+B+O(2^{\omega(q)})
\ \ge\ \tfrac12\sum_{\substack{4\mid h,\ 0<h<D\$q,h)=1}}(R_h+T_h). \tag{4}
```

More generally after the odd payments alone, the left side dominates the sum of $`P`$ over **any** unused coprime indices. In particular one can use multiples of four below $`(1-a)n`$, not just below $`2D`$.

Step 5 [failure count]. Over these omitted $`q`$, $`\sum_q(J+B)=o(n^2)`$. For $`J`$ use the unshifted inverse test of THM_RIGHT_CONTACT Step 7. At denominator $`q`$ no multiple fits except the omitted speed, and only index one fits among nonzero indices. At denominators $`q\pm h`$ use input $`h`$. These denominators lie strictly between $`n`$ and $`2n`$, and $`2(q\pm h)-h>Cn`$ since $`4-5a>C`$. Only $`q\pm h,h,q,q\pm2h`$ can hit. This proves the last two comparisons of (2) with the same loss by an injective change of variables. In these unshifted tests, away from any fixed small endpoint strips the clearance of a failing pair exceeds $`1/n`$ by a fixed multiple of $`1/n`$, so reduced fraction spacing suffices.

For $`h<an`$ the pure test leaves $`h,2h`$ by taking coprime denominator in $`(Cn+2h,3n)`$ as in THM_HIDDEN_HOLES Step 7. For $`(C/3)n<x<n`$ the reduced fractions of denominator $`x`$ can hit only $`x,2x`$. Both tests fail at $`o(n)`$ indices by spacing and $`\sum_{v\le 3n} v/\varphi(v)=O(n)`$, trimming endpoint strips and using inclusion-exclusion for the first. Indeed $`C/3=1-a<x_\pm/n<1`$, so this proves the rest with $`o(n^2)`$ pair losses.

Step 6 [profile form]. Write $`m`$ for profinite Haar probability and

```math
Q(r)=\rho(r)^{-1}\int_{(r,s)=1}\int_0^C f(z,s)\,dz\,dm(s).
```

For almost every $`(y,r)`$ with $`2-a<y<2`$, $`r`$ odd and $`f(y,r)<1`$,

```math
Q(r)-1\ \ge\ \tfrac18\int_{2y-2}^{2}
\mathbb E[f(z,s)\mid (s,r)=1,\ s\equiv r\bmod4]\,dz. \tag{5}
```

Indeed the sum in (4) counts speeds $`2q-2n<v<2n`$, $`v\equiv q\bmod4`$, $`(v,q)=1`$. The endpoint $`v=q`$ is absent. Apply THM_TOTAL_COPRIME Step 2 to (4) after division by $`n`$, testing also those speeds. For any fixed prime cutoff, cumulative interval counts converge uniformly in the endpoints in each cylinder by atomlessness and a finite position grid. The mean tail cost remains $`O(\sum_{p>P}1/p^2)`$ by counting multiples. Then use $`\rho>0`$ a.e. and divide, with the probability of the joint conditioning event equal to $`\rho(r)/4`$.

Step 7 [prime avoidance]. Say an interval in $`d=2-v/n`$ is full at $`\eta\in(0,1/4)`$ if only $`o(n)`$ speeds there with $`\rho(v)>1-\eta`$ are absent. Suppose $`q`$ is odd with $`\rho(q)>1/2`$, and on a window of $`h`$ of length $`\lambda n`$ all designated $`q+jh`$ fall in such an interval. Use one shift $`j=1`$ or $`-1`$, or the first $`k=2,3`$ shifts from $`-1,-2,-4`$. There are at least

```math
c_0 \lambda n / \log^k(2/\eta) \tag{6}
```

multiples of four $`h`$ coprime to $`q`$ where **all** designated speeds are present, for all large $`n`$ with the parameters fixed. Here $`k=1`$ for one shift and $`c_0>0`$ is absolute.

Indeed at primes $`3\le p\le 16/\eta`$ not dividing $`q`$ avoid the roots of $`q+jh`$. At $`3`$ at most two are excluded, and otherwise at most $`k`$. Together with $`4\mid h,(h,q)=1`$, this gives a count $`H\gg\lambda n/\log^k(2/\eta)`$ by the prime product estimate of Mertens, since the ratio to the $`k`$th power product is bounded below by a positive absolute constant. The inclusion-exclusion error is $`O_\eta(2^{\omega(q)})`$. At any larger prime not dividing $`q`$ a single specified residue has count $`H/p+O_\eta(2^{\omega(q)})`$. Summed reciprocal losses across all shifts cost at most $`3\eta H/15+o(n)`$. Discard the resulting exceptions by Markov, and the $`o(n)`$ missing labels using injectivity.

Step 8 [iteration]. By THM_TWO_SIDED_NEAR_UNIT_SAT there is some small $`\lambda>0`$ with $`[0,2\lambda]`$ full at some positive level, taking $`2\lambda<a/6`$. For $`d=D/n\in[a/6,a]`$ use $`q+h`$ with $`h/n\in(d-2\lambda,d-\lambda)`$ in (6). By (4), $`|V_n|\le n+o(n)`$ and Step 5 the whole shell $`[a/6,a]`$ is full at some positive level.

If the shell is full at $`\eta`$, then one of $`q+h,q-h`$ stays in it for $`0<h<an/12`$ (choose the sign from $`d`$). The same proof gives fullness at $`c_1 a/\log(2/\eta)`$ with $`c_1`$ absolute sufficiently small. Whenever $`\eta<c_2 a/L`$ for $`c_2`$ small enough this improves $`\eta`$ by at least a factor two, since $`\eta\log(2/\eta)`$ is increasing here and $`c_2\log(2L/(c_2 a))/L`$ tends uniformly to zero. Finitely many applications give the first line of (1) on the shell.

To cross its endpoint $`d=a`$, take $`d=a+\xi`$ with $`0<\xi<c a/L`$. Retain only $`h/n<a-\xi`$ in Steps 2–5. Now $`x_-/n>1-a`$, $`q-h>n`$, $`q+h<2n`$, $`2q-3h>Cn`$, and the disjointness and failure count are unchanged. The odd payments leave an extra $`\xi n\rho(q)`$ available in (4). For $`h/n\in(a/5,a/4)`$, the labels $`q+h`$ are in the shell, so (6) still forces a cost $`\gg an/L`$, exceeding this extra term and $`n(1-\rho(q))`$ for small enough $`c`$. Thus the strict width consequence holds as stated.

Step 9 [reach 2]. For $`0<d<a/6`$, take $`h/n\in(a/5,a/4)`$ with $`4\mid h`$. Both $`q-h,q-2h`$ are in the shell. Thus (6) gives $`\gg an/L^2`$ good coprime $`h`$. Apart from $`o(n)`$ exceptions, $`h`$ or $`2h`$ is present by the pure test. Hence $`P_h+P_{2h}\ge1`$. These pairs are disjoint, avoid the odd payments, and are below $`(1-a)n`$. Step 4 now gives the second line of (1).

Step 10 [cross 2]. For $`0<q/n-2<c a/L^3`$ use the same window in $`h`$. All three $`q-h,q-2h,q-4h`$ lie in the shell for $`c`$ small enough. For $`\gg an/L^3`$ coprime $`h`$ from (6) they are present and $`2h`$ or $`4h`$ is present. Thus the signed remainders from THM_RIGHT_CONTACT Step 2 at $`2h,4h`$ sum to at least one. These are disjoint pairs of coprime indices below $`q/2`$. The total signed sum on the coprime indices is $`|V_n^*(q)|-\varphi(q)/2`$. By Steps 2–5 there the negative terms number at most $`3(q-2n)+J_q+O(1)`$, where $`\sum_q J_q=o(n^2)`$. This contradicts the upper mass bound outside $`o(n)`$ choices if $`c`$ in both inequalities is sufficiently small. This proves (1).

Step 11 [checks]. The unit_charges oracle checks the full local Boolean implications and all five-position dyadic words. The unit_geometry oracle tests (4) with explicit losses on random and grid lists, and the disjoint indices and strict cutoffs at the upper height $`3-3D/n`$.
