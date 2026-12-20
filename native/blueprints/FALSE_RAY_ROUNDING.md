# [FALSE_RAY_ROUNDING](../claims.jsonl)

AI-assisted proof for independent review.

1. **Step 1 [uses EX_RAY_ROUNDING].** On $`\mathbb T`$ write

```math
E_{q,m}=\{t:\exists j\in\mathbb Z,\ (j,q)=1,\ |qt-j|<1/(Nm)\}.
```

   For every $`T_N\to\infty`$ we give sets covered by unit prices on events $`qm\le NT_N`$ costing $`o(1)`$ in total at cost $`\varphi(q)/(Nqm)`$ each. Covering the same sets by ordinary hits $`\|vt\|<1/N`$ needs at least $`N/21`$ distinct positive integer speeds, of unrestricted height.
2. **Step 2 [uses 1].** Choose $`m\to\infty`$ slowly enough that $`B=\prod_{p\le2m}p\le N`$ and $`3mB\le T_N`$. Among the numbers $`q=1+iB`$, $`N\le i<3N`$, choose $`N`$ with $`\varphi(q)/q\ge1/2`$. Indeed $`1-\varphi(q)/q\le\sum_{p\mid q}1/p`$ has mean at most

```math
\sum_{p>2m}p^{-2}+\frac1{2N}\sum_{p\le3NB}p^{-1}=o(1),
```

   since divisibility by $`p\nmid B`$ imposes one residue on $`i`$.
3. **Step 3 [uses 2].** Let $`U_N`$ be the union of the chosen $`E_{q,m}`$, of total price at most $`1/m`$. Take $`q`$ uniform among the chosen values, $`j`$ uniform among its units, $`y`$ uniform on $`[1/2,1)`$ independently. Then

```math
t=\frac jq+\frac y{Nqm}\pmod1
```

   lies in $`U_N`$. For any fixed speed $`v`$, write $`r=q/(q,v)`$ and $`s=v/(q,v)`$. Given $`q`$, $`vt`$ is distributed as $`(\ell+sy/(Nm))/r`$ modulo one with $`\ell`$ uniform among units modulo $`r`$, by reduction of units and $`(r,s)=1`$. Include $`\ell=0`$ for $`r=1`$. Also $`r/\varphi(r)\le2`$.
4. **Step 4 [uses 3].** If $`r\ge N/2`$, the hit probability given $`q,y`$ is at most $`(2r/N+1)/\varphi(r)\le8/N`$. If $`2\le r<N/2`$ and $`s\le Nm/2`$, the shifted unit stays at least $`1/(2r)`$ from an integer. At $`r=1`$ and $`2m\le s\le Nm/2`$ the displacement lies in $`[1/N,1/2]`$.
5. **Step 5 [uses 3].** For $`s>Nm/2`$ compare with all residues. The function

```math
x\longmapsto r^{-1}\#\{\ell\bmod r:\|(\ell+x)/r\|<1/N\}
```

   has period one and integral $`2/N`$ over a period. The range of $`x=sy/(Nm)`$ has length greater than $`1/4`$, so the average is at most $`10/N`$ by covering it with full periods. Restriction to units costs at most a factor two.
6. **Step 6 [uses 4–5].** The remaining possibility is $`v=s q`$ with $`s<2m`$. At most one chosen $`q`$ can occur, since removing from $`v`$ every prime factor at most $`2m`$ recovers $`q`$. Averaging in $`q`$ gives a hit bound $`21/N`$ for each $`v`$. The union bound proves Step 1.
7. **Step 7 [scope].** A separate estimate rules out this witness as the missed set of a tight almost-cover. Let $`\nu_N`$ choose a denominator $`q`$ with probability $`w_q`$ and then a uniform reduced residue $`j/q`$. Suppose

```math
\sum_q w_q\,q/\varphi(q)=O(1),\qquad
\sum_q w_q^2/\varphi(q)=o(N^{-2}).
```

   For fixed $`C\ge1`$, $`0<\eta<1/4`$ smooth by independent uniform noise on $`[-\rho,\rho]`$, $`\rho=\eta/(CN^2)`$. The resulting densities have bounded limiting $`L^2`$ norms uniformly in $`C,\eta`$.
8. **Step 8 [uses 7].** The squared norm is at most the probability of two independent centers at distance $`\le2\rho`$, divided by $`2\rho`$. The coincidence probability is the second sum in Step 7. For distinct centers given denominators $`q,t`$, the probability is at most

```math
4\rho\,\frac{q}{\varphi(q)}\frac{t}{\varphi(t)}.
```

   Indeed, complete both numerator lists to all residues. Their differences are uniform on the grid of denominator $`\operatorname{lcm}(q,t)`$. Excluding zero leaves a fraction at most $`4\rho`$ within the distance bound.
9. **Step 9 [uses 7–8].** Let $`|V_N|\le N`$, with missed times $`D_N=\{x:\min_{v\in V_N}\|vx\|\ge1/N\}`$ of measure $`o(1)`$ and $`\lim_{C\to\infty}\limsup_N |V_N\setminus[1,CN]|/N=0`$. A center at distance $`o(N^{-2})`$ from $`D_N`$ smooths into points missed by $`V_N\cap[1,CN]`$ at radius $`(1-2\eta)/N`$. Their measure is at most

```math
|D_N|+2|V_N\setminus[1,CN]|/N+4\eta.
```

   Apply Cauchy–Schwarz with Step 7, then send $`C`$ to infinity and $`\eta`$ to zero. Thus the original center law assigns vanishing mass to any such neighborhood. Step 3 satisfies Step 7 since $`q>NB`$, and its displacements are $`o(N^{-2})`$. Hence its samples are covered with probability tending to one by any such $`V_N`$.
10. **Step 10 [checks].** [The oracle](../oracle.py) function `verify_ray_rounding` tests 2,096 exceptional products, 2,021 exact shifted interval counts and 760 nonzero grid collision bounds.
