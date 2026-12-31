# Individual height limits and the cost of exceptional positions

Candidate extension for independent review. The proof uses the arithmetic cells X2–3, binary result Y and one cancellation from Z6, reconstructed in [the review](blueprint.md). H7–9 have a finite rational certificate in [verify.py](verify.py). There are no additional research inputs. [A](arbitrary.md) uses H1–9 to allow arbitrary distinct insertions, while H10–12 below treat the individual limits directly.

**H1. Statement.** Let $`N=2n,\ m\to\infty,\ m=o(N)`$. In $`[1,N-1]`$, replace each $`q_i=N-2i`$, $`1\le i\le m`$, by $`t_i q_i`$. Allow independently any integer

```math
2\le t_i,\qquad 2i t_i\le N.
```

One may restrict the menu at each position arbitrarily if both 2 and 3 remain. The new speeds belong to $`[(t_i-1)N,t_iN)`$, hence are distinct and outside the retained set. All races have $`N-1`$ speeds. With strict height inequalities, $`1/N`$ is a closed witness. Equality puts a speed at a multiple of N and removes this particular witness.

Write $`p`$ for strict length at radius $`1/N`$, $`P=N^2p/(2m^2)`$. Use Y's $`y_i=i/m, W_i=\prod_{3\le p\le6m,\ p\mid n-i}(1-1/p)`$ over primes and $`c_i=\mathbf1_{3\nmid n-i}`$.
Project to $`b_i=3`$ when $`t_i\ge3`$ and $`y_i<1/3`$, and to 2 otherwise. Uniformly,

```math
P(t)-P(b)\ \ge\ \frac{1}{300m}\sum_{i:t_i\ne b_i}y_i W_i-o(1). \tag{H}
```

Thus the minimum has the same leading term as Y6. Let $`s_i^*=2+\mathbf1_{y_i<\theta_{c_i}}`$ denote Y's threshold multipliers and $`E=\{i:t_i\ne s_i^*\}`$.
Then $`P(t)-\min P=o(1)`$ iff $`|E|=o(m)`$ **and**

```math
\frac1{m^2}\sum_{i\in E}\sum_{\substack{2i\le F<2it_i\\ \gcd(F,q_i)=1}}(2i/F-1/t_i)=o(1). \tag{R}
```

For bounded menus the second condition follows from the first. For unbounded menus H12 shows why it matters.

**H2. Cells.** By X2 only single original hits occur since all holes are even. In row l, use $`2l\le F<N,\ (F,q_l)=1`$, with variable $`0<z<2l/F`$, weight $`w_l/m^2,\ w_l=N/q_l`$ per unit z in P. The own test requires $`z>1/t_l`$, since $`t_l\le N/2`$. An off-diagonal hit of source i with multiplier t occurs precisely when

```math
|t q_i z-Nj|\le q_l,\quad jF\equiv 2t(l-i)\pmod {q_l},\qquad 0\le j\le t.
```

We prove (H) for each fixed global cap B at least 315, with the same margin for every B. H10–11 then remove B.

**H3. Fixed cap geometry.** Eventually X3 applies since $`N>(6B+2)m`$. All congruences lift to equalities on possible success cells. Every off-diagonal source has $`i<l`$, $`j=2h`$, $`0<2h<t`$, $`F=t(l-i)/h>2l`$. Indeed F is odd, and $`F=2l`$ is excluded. Write

```math
g=(h,t),\quad a=h/g,\quad d=t/g,\quad l-i=a v,\quad F=d v.
```

Then d is odd and exceeds $`2a`$. The contact before clipping lies between $`(2h-1)/t`$ and $`(2h+1)/t`$ up to $`O_B(m/N)`$ errors. The cap itself is $`2l/F=(2h/t)l/(l-i)`$.
A contact of an even t is contained in that of its odd part u if $`u>1`$, since the full power of two dividing t divides h. For $`u=1`$ no off-diagonal contact exists.

**H4. Uniform counts.** Single-source or single-target charges below use units mP. We suppress additive errors bounded by numbers $`e_i\ge0`$ with $`\sum e_i=o_B(m)`$, meaning little-oh for each fixed B. Each row or source has $`O_B(m)`$ potential intervals, so endpoint shifts and replacing w by 1 are admissible. For fixed a,d above, admissible v must be odd and prime to $`n-i`$, since $`(v,n-l)=(v,n-i)`$. If $`3\mid d`$, also require $`3\nmid n-l`$. Thus the density per l is at most $`W_i\rho`$, where

```math
\rho=\frac{1}{2a}\begin{cases}2/3&3\mid d,\ c_i=1,\\1&\text{otherwise}.\end{cases}
```

Indeed $`3\nmid a`$ in the first case, and if $`3\mid n-i`$ the extra exclusion is automatic. Ignore other factors of d. These are upper integral estimates, not pointwise densities.
As in Y3, first use a fixed prime cutoff D including all fixed moduli. Counting residue classes against bounded piecewise monotone weights costs $`O_{B,D}(1/m)`$ after normalization. For actual tests on F or v the omitted pairs number $`O_B(\sum_{D<p\le 2Bm}(1+m/p)^2)`$. The average product error is $`O_B(\sum_{D<p\le 2Bm}(1/p+1/m)/p)`$. Send m then D to infinity. This justifies all errors before summing over any chosen source or target sets. No estimate divides an error by $`W_i`$.

**H5. Separate the extra and shared ranges.** For each changed target i reserve only the extra range $`1/\min(t_i,315)<z<1/b_i`$ below the projected threshold, clipped by $`2i/F`$. Restrict F to be prime to every odd prime through 315. No source of multiplier $`\le315`$ can block this, because d from H3 divides F. Among F prime to $`q_i`$ the added exclusions cost at worst the factor
$`\delta=\prod_{3\le p\le315}(1-1/p)>19/100`$
over primes, by H4. With $`L(v,b)=\log(v/b)+1/v-1/b`$, integration in $`F/(2i)`$ gives a gross saving at least

```math
y_i W_i (19/100)L(\min(t_i,315),b_i).
```

Here $`L(v,b)=\int_1^v(1/x-1/v)dx-\int_1^b(1/x-1/b)dx`$.

On shared ranges $`z>1/b_l`$, charge changed sources all their old outgoing hits. Credit all their new outgoing hits. New hits are disjoint from one another and unchanged sources, by X3 for 3 and the absence of outgoing doubles. The union bound on old hits is in the safe direction. For each source above 315 charge its entire old outgoing hits once, including any on reserved ranges. Everything else outside the shared and reserved ranges can only increase $`P(t)-P(b)`$.

**H6. Credit.** Write $`y=y_i,\ x=l/m,\ r=1/y,\ \gamma=1/2`$ for type 0 and $`1/3`$ for type 1. Changed sites with $`y\ge1/3`$ have no new hits. For changed sites below this level, the new 3 earns above $`1/2`$ the credit from Y2–3,

```math
y W_i\gamma\int_3^r f(1/s)\,ds,\qquad f(1/s)=1/6+2/(3(s-1)).
```

Use zero for $`r\le3`$. On the low shared range $`1/3<z<1/2`$, only targets $`x<1/3`$ projected to 3 matter. We will consume the low credit for at most one row per source. Unused credit is discarded.

**H7. Large fixed multipliers.** For $`t>315`$ each h costs at most $`2/t`$ in length times density at most $`W_i/(2a)`$, over the whole unit interval of x. Thus the total charge is at most $`W_i C_t`$, with

```math
C_t=\frac1t\sum_{0<h<t/2,\ t/(h,t)\ {\mathrm{odd}}}\frac{(h,t)}h\le 1/18.
```

The certificate checks $`316\le t<2048`$ rounding each summand of $`C_t`$ upward to a multiple of $`10^{-8}`$. For larger t group by odd $`d\mid t`$. For each $`d>1`$, the sum of reciprocals of a is at most $`1+\log(d/2)\le1/3+\log d`$. For the odd part u, divisor pairing bounds $`t C_t`$ by $`\tau(u)(1/3+\tfrac12\log u)`$, where $`\tau`$ counts divisors. For odd u, $`\tau(u)\le2u^{1/3}`$. Indeed the maxima of $`(e+1)p^{-e/3}`$ are at e equal to 2 for 3, 1 for 5 and 7, and 0 for larger primes, with product $`12/315^{1/3}<2`$. The resulting bound $`2t^{-2/3}(1/3+\tfrac12\log t)`$ decreases and is below $`1/18`$ at 2048. Consequently the net charge after H6 is at most $`y W_i/6`$, as $`\gamma f\ge1/18`$ for $`s>3`$. H5 pays this with margin greater than $`yW_i/300`$.

**H8. Small fixed multipliers.** For $`t\le315`$, odd part 1 or 3 gives no net charge. In the latter case old hits are contained in the projected 3, or impossible for $`y\ge1/3`$. A changed site of multiplier 3 has $`b_i=2`$, all others have $`t_i\ge4`$, so H5 pays the margin. Otherwise use the odd part $`5\le u\le315`$ as upper bound for outgoing hits and lower bound for own cost. Recompute H3–4 with t replaced by u.
For $`0<2h<u`$, put $`\lambda=u/(u-2h),\ A=(2h-1)/u,\ D=(2h+1)/u`$. Both bands below vanish for $`s=x/y\le\lambda`$ because $`F>2l`$. For $`s>\lambda`$ set

```math
J=\min(D,2hs/(u(s-1))),\quad U_h(s)=(J-\max(A,1/2))_+,\quad
V_h(s)=(\min(J,1/2)-\max(A,1/3))_+.
```

Normally $`\sigma_h(s)=\rho_h`$ from H4. Only for $`(u,h)=(5,1),(15,3)`$ and $`s>3`$ replace it by $`c_i/6`$.
Indeed these rows use $`F=5(l-i)`$. If $`3\nmid n-l`$ then $`3(l-i)`$ is also prime to $`q_l`$, and the low segment is covered in length by the new triple on its own F, up to the endpoint error of H4. This consumes no credit above $`1/2`$. When $`3\mid n-l`$, type 0 is impossible, and type 1 allows one residue at 3 and one parity, giving density at most $`W_i/6`$.
The net charge is at most $`y W_i K(r)`$ with

```math
K(r)=\sum_h\left[\rho_h\int_1^r U_h(s)ds + \int_1^{r/3}\sigma_h(s)V_h(s)ds\right]
  -\gamma\int_3^r f(1/s)ds,
```

where empty ranges give zero. The limit $`r/3`$ enforces $`x<1/3`$ without assuming anything about which of those targets actually use 3.

**H9. Certificate for all real r.** The [certificate](verify.py) proves for both types and every odd $`5\le u\le315`$ that $`K(r)+1/300<(19/100)L(u,3)`$. For the right side use the first twelve positive terms of $`2\sum_{k\ge0}z^{2k+1}/(2k+1)`$ at $`z=(u-3)/(u+3)`$ for a lower bound on the logarithm.
Write $`U^*,V^*`$ for the bands with J replaced by D. For $`1\le r\le3`$ take $`B_0=\sum\rho_h(3-\lambda)_+ U_h^*`$. For $`r>3`$ the derivative is a.e.

```math
K'(r)=\sum_h(\rho_h U_h(r)+\sigma_h(r/3)V_h(r/3)/3)-\gamma f(1/r).
```

If $`\sum\rho_h(U_h^*+V_h^*/3)\le\gamma/6`$, the initial bound suffices. Only 15 of 312 pairs remain.
On each interval $`[a,b]`$ of width 1/4 from 3 through 200 (1/8 for type 1 with u=15), bound each band at its earliest possible active argument, taking the right limit at activation, or zero if never active. J is decreasing after activation. Use the largest applicable density and subtract $`\gamma f(1/b)`$. Accumulate these upper slopes times width from $`B_0`$, keeping the maximum of all prefixes. This also bounds every interior value by linear interpolation of the upper bounds. Beyond 200 every band has activated, so take bands at 200 and $`200/3`$ and subtract $`\gamma/6`$. The resulting tail slope is strictly negative in all 15 cases. This proves (H) at each fixed B by H4–8.

**H10. Counting possible modular wraps for arbitrary heights.** For source i write $`t=t_i`$. On an off-diagonal own-clear cell of row l, $`j=0`$ is impossible. It would give $`t q_i=v q_l`$ for integer v and require $`t_l>v`$. But $`v\ge t`$ by the speed intervals, hence $`v q_l>(v-1)N`$ and the only possibility is $`v=t, l=i`$.
For $`1\le j\le t`$ write

```math
jF=2(t-k)l+kN-2ti,\qquad -4tm/N<k\le1.
```

Indeed $`k q_l=jF-2t(l-i)>-2tm`$ and $`NjF\le t q_i zF+q_l F<2lt q_i+q_l F`$ gives $`Nk<2ti+F<2N`$. For fixed j,k there are at most $`1+m(2(t-k),j)/j`$ choices of l by the linear congruence modulo j. Then F is forced and each contact has weighted length $`\le2N/(t q_i)`$. The total outgoing charge in mP, denoted by $`A_i`$, is therefore bounded by

```math
A_i\ll(1+tm/N)\left(1/m+\frac{\sqrt t(1+\log t)}t\right)
  \ll t^{-1/4}+1/m+t/N+(m/N)t^{3/4}.
```

Here $`\sum_{j\le t}(D,j)/j\le\tau(D)(1+\log t)`$ by grouping divisors, and $`\tau(2(t-k))\ll\sqrt{t}`$ by pairing. This counts all possible contacts, even beyond the bands used in H5.

**H11. Remove the fixed cap.** Set $`t_i'=\min(t_i,B)`$ for fixed $`B\ge315`$. Its projection b and changed set in (H) are identical to those of t. On every success of the truncated race the original own tests pass. Only an original source of height above B can obstruct it. By H10 and $`t_i\le N/(2i)`$,

```math
P(t)\ge P(t')-m^{-1}\sum_{t_i>B} A_i
  \ge P(t')-O\left(B^{-1/4}+\log(2m)/m+(m/N)^{1/4}\right).
```

Apply (H) at fixed B and then let B increase. This proves the uniform claim, even for arbitrarily slow growth of m relative to N.

**H12. Stability and failure of an unweighted converse.** By Y4, positive proportions give positive average $`y_iW_i`$, after excluding a small initial interval. Thus (H) and Y5 imply $`|E|=o(m)`$ for near minima. Whenever $`|E|=o(m)`$, the total outgoing of exceptional sources is $`o(1)`$ in P by H10–11, for both lists. Unchanged binary sources can block only $`O(m)`$ total length per exceptional target in unnormalized z units, since each has at most three positive j and boundedly many k, hence boundedly many F. Removing these hits costs $`o(1)`$ in P. Consequently $`P(t)-P(s^*)`$ equals the sum in (R) with each term weighted by $`w_i`$, up to additive $`o(1)`$, as the binary own contribution there is also $`o(1)`$. The weights are uniformly $`1+o(1)`$ and summands nonnegative, proving the iff.
Take $`N=2m+2^{2m+10}`$, change just $`t_m`$ to $`2^m`$ in the threshold list. Only odd F occur at m. For $`0\le k\le m-2`$, the block $`[2m2^k,2m2^{k+1})`$ contributes at least $`m2^k(2^{-k-1}-2^{-m})\ge m/4`$ before division by $`m^2`$. Thus one exception can cost at least $`1/4-o(1)`$ in P. No finite exact optimizer classification or conclusion about general Lonely Runner races follows.
