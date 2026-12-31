# 1. The rows and their limiting law

1. Use the assumptions of [Report §3](claim.md). Write a speed as $`G u/b`$, reduced, $`b\mid G`$. Pass to a subsequence fixing occurrence of every divisibility $`b\mid G`$ eventually. For each $`b`$ take the weak density $`f_b(U,J)`$ of present numerators, with $`U=u/n`$ and $`J=u`$ in $`Z=\widehat{\mathbb Z}`$, mass $`1/n`$ per speed, reference measure $`dU\,dJ`$ with additive Haar probability in the second variable. This is an ordinary diagonal extraction on bounded intervals and residue classes. Counting all integers gives $`0\le f_b\le1`$, supported on $`U>0,(J,b)=1`$. It vanishes for unavailable denominators. Countably many null sets can be removed. Mass is at most one in total. Separate the prefix $`b=1,\ 0<U<1/2`$, where $`f_1=1`$. Call the rest the tail, of mass at most $`1/2`$. These names refer to the limiting measures.

2. Sample $`q\asymp n`$, a unit $`A`$ modulo $`q`$ and any of its $`G`$ lifts, with time

```math
t=(A+z/n)/(Gq).
```

Use $`x=q/n`$, and $`h\equiv-A^{-1}\pmod q`$ in any window of length $`q`$, $`y=h/n`$. Write $`\ell=(hA+1)/q`$. A hit is precisely

```math
u=rh+m q,\quad r\ell+mA\equiv0\bmod b,\quad |zU-r|< b x,\qquad r,m\in\mathbb Z.
```

Indeed $`uA+r=q(r\ell+mA)`$. We work away from null real boundaries. Write $`\gamma,\alpha`$ for $`q,h`$ in $`Z`$. Before normalizing the law is $`dx\,dy\,d\gamma\,d\alpha`$ restricted to $`(\gamma,\alpha)=1`$, with $`z`$ in any bounded open interval in the positive half-line. The lift variables in $`Z`$ satisfy $`\ell\gamma-A\alpha=1`$, uniform among solutions. Equivalently add $`(\alpha,\gamma)s`$ to $`(\ell,A)`$ with $`s`$ Haar. For a finite selection of available denominators this agrees on their lcm with uniform actual lifts, by the finite congruence and primitivity. Extra unused coordinates may be adjoined independently conditional on the observed ones.

3. Form columns indexed by $`b,r,m`$ with $`U=r y+m x>0,\ J=r\alpha+m\gamma`$ and the indicated lift and real tests. Assign each eligible column value $`f_b(U,J)`$, zero otherwise. Their sum $`S`$ satisfies

```math
S\ge1,\qquad S\ge1+f_b(U,J)f_{b'}(U',J')
  \quad\text{for any two eligible columns with }rm'\ne r'm. \tag{1}
```

If there is only one possible central column ($`r=0`$), its value $`c`$ can be tested more strongly. Wherever $`c<1`$, the sum of all noncentral values must be at least one. With several central columns the same assertion holds where the sum of their values is less than one.

4. Details of transfer, adapting the two-column argument in Grid Lines §2 (repository file archive/legacy/grid-lines/pairs.md). On any compact positive $`x,z`$ ranges and bounded $`y`$, use counting mass $`1/n^2`$ per primitive pair, uniform lifts and Lebesgue $`dz`$. Repeated representatives of $`h`$ cost a bounded factor. The pushforward to time has bounded density independent of $`n,G`$, since the centers are distinct modulo one for reduced $`A/q`$, spaced at least $`1/(G\max q^2)`$, with shifts $`O(1/(Gn^2))`$. Thus the limsup failure mass on the truncation through H tends to zero as H grows, by the iterated limit of Report §3. On each fixed box $`b,U\le H`$ only finitely many columns occur. Finite residues of the lift have the law in §2. For two nonparallel columns change variables by the integral matrix with rows $`(r,m),(r',m')`$. The two numerator marks have product empirical measure in image coordinates, restricted to the finite-index image lattice. Its index cancels the real Jacobian on returning to the original coordinates. All finite residue tests transport by the same map. A single mark follows by adjoining an independent unmarked column. Restrict first to primitive pairs at primes through $`P`$. The remaining error is $`O(\sum_{k>P}k^{-2})+o(1)`$ by counting joint multiples through $`O(n)`$ and removing $`h=0`$. This proves the claimed conditional expectations given ordinary real and profinite data by testing intervals and finite cylinders. Distinct active columns count different labels for large $`n`$, since $`r`$ is bounded and fixed by $`uA\bmod bq`$ and the representation then fixes $`m`$.

5. Equivalently extract the joint limiting law of all bounded-column bits by a diagonal subsequence. At least one eligible bit equals one almost surely, by the iterated failure bound. Taking the expectation of their sum gives (1), using the pair calculation. To check the extra assertion group all central bits into the single mark that none is present. This is a bounded function of $`q`$, hence has the same product rule with each noncentral bit. Only finitely many central terms are used at first, then take the decreasing limit of the miss indicators by bounded convergence. Its conditional expectation is positive wherever the central sum is below one. Divide the expected noncentral count times that indicator by this expectation. This proves §3. The transfer only uses a lower bound on the tested success via actual coverage. It assumes no equidistribution of selected labels.

# 2. Restricting the lifts and the orders

6. Put $`\psi(\gamma)=\prod_{p\mid\gamma}(1-1/p)`$, positive almost surely by summability of $`p^{-2}`$. For an integer $`B\ge1`$ we can take the lift $`A`$ to have the marginal law $`B`$ times a uniform profinite unit provided $`(B,\gamma)=1`$. First impose this at primes through $`P`$, including the prime divisors of $`B`$, leaving higher primes free. At primes dividing $`\gamma`$, $`A`$ is already a unit and is correlated with $`\alpha`$. The free-lift parametrization of §2 remains applicable. The restriction does not change the law of $`\alpha`$, additive conditioned on primitivity. We give details of convergence, including estimates needed for nearly unit orders in [Anchors](anchors.md).

7. Fix $`x,\gamma`$ away from null sets, put $`y`$ in a full period of length $`x`$ (when needed recompute $`\ell`$ after changing representatives), and average $`z`$ on a fixed interval in $`(0,\infty)`$. For noncentral columns the integrated cost per unit $`f_b(U,J)\,dU\,dJ`$ is at most

```math
\frac{1}{\psi(\gamma)}\frac{g}{b\beta(M)}\,C_B
\sum_{\substack{r\ne0,\ g\mid r\\(r,M)=1}}
\Pr_z(|zU-r|< b x),\quad
g=(J,\gamma),\quad \beta(M)=\varphi(M)/M, \tag{2}
```

where $`M`$ is the product of primes of $`b`$ through the cutoff not dividing $`B\gamma`$. Indeed without lift constraints substitute $`y\mapsto U`$, cost $`1/|r|`$, and sum over a complete residue system of $`m\bmod |r|`$. For each $`m`$, $`J`$ has density at most $`|r|/\psi(\gamma)`$ on $`J\equiv m\gamma\bmod r`$. Primitivity gives $`(J,\gamma)=(r,\gamma)`$, so exactly $`g`$ possible residues before any further exclusions. Without conditioning, the lift congruence has probability $`1/b`$ because its coefficient in the free parameter is $`J`$, a unit modulo $`b`$. It forces $`AJ\equiv-r\bmod b`$. The unit conditions give the stated factors and primes dividing $`B`$ cost at most a fixed constant. For $`b,U\le H`$, with $`\gamma`$ a unit through a sufficiently large cutoff depending on $`H,B,x,z`$, at the full restriction the cost is at most

```math
\frac{1}{\psi(\gamma)}\,\mathbb E_{A}\#\{r\ne0:r\equiv-JA\bmod b,\ |zU-r|< b x\} \tag{3}
```

averaged in $`z`$. Here $`A=B`$ times an independent unit. This follows since $`g=1`$ is necessary and the lift condition reduces to that congruence. For $`x=1/2`$ the count is at most one.

8. Here and below constants for bounded ranges of $`x,z`$ can depend on them and the averaging interval. For $`T=\max(2,U,b)`$, (2) is bounded by

```math
C_{B,z,x}\,\psi(\gamma)^{-1}
  \left(1+ T^{1/16}1_{\{T^{1/2}<g\le C T\}}\right). \tag{4}
```

Indeed $`g`$ is prime to $`b`$. The summands are at most $`O(b/T)`$, supported on $`|r|\le CT`$, giving the crude $`O(1/\beta(M))`$ bound if $`g\le CT`$. For $`g\le T^{1/2}`$, count $`r/g`$ prime to $`M`$ by inclusion-exclusion, at most $`O((T/g)\beta(M)+\tau(M))`$. Use $`\tau(m),m/\varphi(m)\ll_\epsilon m^\epsilon`$, from their Euler factors by bounding each large-prime factor by the corresponding $`\epsilon`$-power and absorbing finitely many small primes. This proves (4) uniformly in the lift cutoff.

9. For product probability laws of $`\gamma`$ with

```math
\Pr(d\mid\gamma)\le C_0 d^{-3/4}\quad(d\ge1), \tag{5}
```

the integral of the second term in parentheses in (4) against the profiles, restricted to $`T>H`$, tends to zero in expectation uniformly. In a dyadic band of size $`R`$ count $`D(J)=\#\{d\le C'R:d\mid J\}`$. For $`D\le R^{1/8}`$, use (5) and a union bound, gaining $`O(R^{-1/4})`$ before the $`T^{1/16}`$ cost. For the rest, $`\int D^k\,dJ\ll_{k,\epsilon} R^\epsilon`$ for every fixed $`k,\epsilon>0`$. Indeed expand over tuples, weight by the reciprocal lcm, and bound the number of tuples with lcm $`l\le(C'R)^k`$ by $`\tau(l)^k`$. Hence the exceptional $`J`$ have measure smaller than any prescribed negative power, enough even in the whole $`O(R^2)`$ box of $`b,U`$. This also proves finiteness of the cost for almost every ordinary $`\gamma`$. Consequently after the prime cutoff tends to infinity the noncentral sums in §3 converge in integrated tests conditional on almost every $`\gamma`$, using (4) to discard tails. One can couple all laws by taking the final lift coordinates at primes already restricted and the original ones elsewhere. On each finite selection of columns the lift stabilizes.

10. Central hits require $`u=j q,\ b\mid A,\ j z<b`$. At full restriction only $`b\mid B`$ remain. For completeness, unwanted central terms really disappear as the restriction grows, in the integrated $`x,\gamma`$ law. At a finite cutoff $`P`$, an eligible $`b\nmid B`$ must have a prime above $`P`$, and $`b\mid A`$ has probability at most $`C_B/b`$ for primitive inputs (zero at common primes with $`\gamma`$). Writing $`j\le Cb`$, changing $`x\to U=jx,\ \gamma\to J=j\gamma`$ cancels the real and finite factors. Thus the total is bounded by

```math
C_B\sum_{b>P}\int_{U\le C'b} f_b(U,J)
  \frac{\#\{j\le C b:j\mid J\}}{b}\,dU\,dJ=o(1).
```

The divisor count is at most $`Cb`$ and the profiles integrable. The no-central conditional inequality of §5 passes too, using the central miss mark for the finitely many intended columns, or the convergence of the sums in §3. In the applications where an integral central candidate remains, use it only where it is geometrically eligible.

11. **Unit orders.** We also use $`\gamma`$ a uniform unit at all primes, $`\alpha`$ additive independent, with $`A`$ either an independent unit or unrestricted, or in some cases a fixed profinite value. First take $`\gamma`$ unit through $`P`$. These laws satisfy (5) uniformly and $`\psi(\gamma)\to1`$ in probability. The bound (4) gives uniform integrable tail control on $`\psi\ge1/2`$ by §9. For the unit lift the only possible central denominator is one. For unrestricted lifts use the size exclusions below, then condition the lift at finitely many primes as in the next paragraph. The unit-order passage here is needed with unrestricted or fixed lifts only when all tail $`U/b\ge1/2`$ and $`x<1/2,z>1`$, or all tail $`U/b\ge1,\ 1/2<x<1,z>1,`$ or $`x>1/2,\ z<1`$ with $`x<z`$ and all tail $`U/b\ge1`$. In these cases tail central terms are excluded by size. Prefix central terms are excluded by $`z>1`$ or $`x>1/2`$.

12. Under these exclusions first condition unrestricted lifts at finitely many primes to any positive-probability cylinder with the order unit there, using the unconditional bound (4) times the fixed conditioning cost. For each fixed column the law after restriction of the order through $`P\to\infty`$ converges in the needed tests. Indeed under unit orders the marginal density of $`J=r\alpha+m\gamma`$ is bounded by $`|r|`$ for $`r\ne0`$, and through $`P`$ one may work on $`\psi\ge1/2`$ with bound $`2|r|`$. Approximate profiles by continuous functions in $`L^1`$ on bounded boxes, using $`dy=dU/|r|`$. Finite residues then pass directly and real boundary sets are null. This proves (1) in the limit, by truncation using §9. At full unit orders the lift test is just

```math
r\equiv-A J\bmod b.
```

For **every fixed $`A`$** the exact noncentral integral over a full $`y`$-period, $`\alpha,\gamma`$, is

```math
\sum_b\int f_b(U,J)\#\{r\ne0:r\equiv-AJ\bmod b,\ |zU-r|<b x\}\,dU\,dJ. \tag{6}
```

This follows from §7 with exactly one $`m\bmod |r|`$ for each $`\gamma,J`$. In particular the multiplier is at most $`1+\lfloor2x\rfloor`$ almost everywhere, giving uniform tails independently of $`A`$. Hence one may shrink the finite cylinders to a single lift under the stated central exclusions. For unit lifts one may equivalently restrict the lift directly by §§6–10. Formula (6) also justifies approaching $`x=1/2`$ and $`z=1`$ from the allowed sides and taking arbitrary fixed interior parameters by $`L^1`$ continuity after finite truncation. Central candidates absent almost everywhere in a specified open range stay omitted at a one-sided limit from that range. These arguments concern sums and the two-column bound, never a product rule for parallel columns.
