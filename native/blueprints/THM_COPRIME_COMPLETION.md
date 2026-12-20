# THM_COPRIME_COMPLETION

AI-assisted proof for independent review.

**Step 1 [OBJ_COMPLETION_COST].** Let $`d\ge1`$ be integral, $`c=(10^6d)^{-d-3}`$, $`n\ge e^{10^6}/c^2`$. Suppose $`V`$ consists of $`n`$ distinct pairwise coprime positive integers. Assume that all but at most $`K=\lfloor c^2 n\rfloor`$ speeds admit **one common presentation**

```math
Dv=a_v\cdot g,\qquad D,\|a_v\|_1\le e^{cn},
```

where $`g,a_v\in\mathbb Z^d`$ and $`D`$ is a positive integer. Then

```math
\Pr_{t\in\mathbb R/\mathbb Z}\left(\min_{v\in V}\|vt\|>\delta\right)
  \ge e^{-200n},\qquad \delta=1/n+e^{-n/100}.
```

There is no size bound on the pivots or the omitted speeds, no rank condition on the relations, and no hypothesis on lower-dimensional instances. We do not use a polynomial-height extraction theorem. First we prove the digit estimate, a quantitative vector version of [First Height](THM_FIRST_HEIGHT.md) Steps 1–5.

**Step 2 [OBJ_LIFT_LOAD].** Consider at most $`K`$ triples $`(B_v,b_v,s_v)`$ with $`B_v\ge2`$ integral, $`b_v\in\mathbb Z^r`$ jointly primitive with $`B_v`$, $`s_v\in\mathbb R`$. For uniform independent residue coordinates $`y`$ modulo the common lcm, test bad arcs of length $`\le4/n`$ on $`b_v\cdot y/B_v+s_v`$. Suppose at each prime $`p`$,

```math
\sum_{p\mid B_v}\sqrt{p/B_v}<\lambda\log p,\qquad \lambda=10^{-8}.
```

Call tests small if $`B_v\le1000K`$. The event $`F`$ avoiding the small tests has probability at least $`2^{-K}`$. On conditioning on $`F`$, the sum of the probabilities of the larger tests is below $`1/50`$, uniformly even when the large offsets are reset to any constants.

**Step 3 [2].** For small tests put $`P_v`$ equal to the greatest prime factor and $`x_v=4(B_v/P_v)^{1/4}/B_v`$. Then

```math
\sum_{p\mid B_v}x_v\le4\lambda\log(p)/p,\qquad
\sum_{p^2\mid B_v}x_v\le4\lambda\log(p)/p^{5/4}
```

over small tests by $`x_v\le(4/p)(p/B_v)^{3/4}`$. Thus $`x_v<1/2`$. For small $`v`$ the sum over other small neighbors sharing a prime is at most $`4\lambda(1+\log(B_v/P_v))`$. Its bad probability is at most $`4/n+1/B_v\le2/B_v\le x_v\prod_{w\sim v}(1-x_w)`$ using $`\log(1-x)\ge-2x`$ on this range. Conditional bad probabilities stay at most $`x_v`$ given any other small misses. Induct on the number conditioned, omitting neighbors for independence then restoring them one at a time using the earlier bounds. This proves the claim for $`F`$.

**Step 4 [3].** In a large test keep uniform, at each prime, a suffix of its base-$`p`$ digits ending with the highest (possibly empty), in all coordinates. Given all other digits these yield a uniform grid of order $`J`$ equal to the product of the retained place sizes, by joint primitivity and CRT. Hence the test conditional on $`F`$ costs at most $`(4/n+1/J)\exp(2\sum x_w)`$, summed in the exponent over small tests using any retained digit by Step 3.

Write $`Y=\log(K)/100`$. For $`1000K<B_v\le K^{3/2}`$ touching $`p\le Y`$, keep all digits. The inflation is at most $`B_v^{8\lambda}\le K^{1/8}`$ and there are at most $`\lambda K^{3/4}Y\log Y\le K^{13/16}`$ such tests by the loads. Their total cost is below $`1/200`$.

**Step 5 [3–4].** For every remaining large test, make the lowest digit at each $`p\le Y`$ unavailable. This leaves product $`>1000K`$, since either none is lost or $`B_v>K^{3/2}`$ and the product lost is at most $`4^{2Y}<K^{1/4}`$. Here $`\operatorname{lcm}(1,\ldots,h)\le4^{2h}`$ by rounding up to a power of two and using $`L_{2t}\mid L_t\binom{2t}t`$ for $`L_t=\operatorname{lcm}(1,\ldots,t)`$. Take the available suffixes prime by prime until $`J\ge1000K`$. Small tests meeting them at $`p\le Y`$ use at least two digits there. Thus the inflation is at most

```math
\exp\!\left(8\lambda\left(\sum_{j\ge2}\frac{\log j}{j^{5/4}}
  +\frac{\log(1000K)}{Y}+1\right)\right)<2
```

by Step 3, allowing one last prime. The series is below 30 by integral comparison. The remaining total cost is below $`2K(4/n+1/(1000K))<1/200`$. This proves Step 2.

**Step 6 [1].** We may assume fewer than $`0.51n`$ speeds are at most $`A=\lfloor e^{0.11n}\rfloor`$. Otherwise use [Coprime Shells](THM_COPRIME_SHELLS.md) Steps 2,6–8 in their elementary form. Every $`h\binom{h-1}j`$ divides $`L_h`$ by factorial valuations. Summing the resulting bounds gives $`L_h\ge2^{h-1}`$. If no even speed exists or the unique even speed $`e_0`$ is at least $`2^{800}A`$, take $`q=2`$. Otherwise take $`q=2j\nmid e_0`$ with $`j\le2+\lceil\log_2 e_0\rceil`$ by $`L_j\ge2^{j-1}`$. Then $`q<0.4n`$. Start at $`1/q`$ and add uniform noise on $`[0,2^{-i}/(4qA)]`$ averaging $`0\le i<400q`$. All speeds $`\le A`$ clear. If the resulting phase interval has length $`T<1/(2q)`$ the speed clears because it is not divisible by $`q`$. Otherwise the hit probability is at most $`2\delta(1+1/T)`$ by complete periods and a remainder. Over such scales $`\sum 1/T\le4q`$. Thus the calculation costs at most $`2\delta\cdot0.49n(1+4/400)<0.995`$ over all remaining speeds. The density bound yields at least $`0.005\cdot 2^{-400q}/(4qA)>e^{-200n}`$.

**Step 7 [6].** Initially put $`b=cn`$, $`r=d`$. If a nonzero integral $`m`$ with $`\|m\|_1\le e^{50db}`$ annihilates $`g`$, eliminate a pivot with nonzero coefficient by multiplying through by that coefficient and changing signs to keep $`D`$ positive. Replace $`b`$ by $`100db`$ and decrease $`r`$ by one. Both $`D`$ and the coefficient norms remain at most $`e^b`$. Throughout,

```math
b\ge cn,\quad d^2 b<10^{-10}n,\quad d+\log n<10^{-8}b.
```

Rank one is impossible: all represented rows then lie on one line in the coefficient space. On any such line with two or more positive speeds, the integral row multipliers on a primitive vector are proportional to their speeds. Since the speeds have gcd one, the speeds are bounded by the row norms. Step 6 would fail. Stop with $`r\ge2`$ and no such relation.

**Step 8 [2,7].** Record every outsider expressible as

```math
D B_v^0 v=b_v^0\cdot g,\qquad 1\le B_v^0\le e^{20db},\qquad \|b_v^0\|_1\le e^{20db},
```

in reduced form. The rational coefficients are unique by Step 7 after clearing two denominators. Start $`P=1`$ and write $`D'=PD`$, $`D' B_v v=b_v\cdot g`$ in reduced form. Whenever the load in Step 2 on the recorded outsiders fails its bound, replace $`P`$ by $`pP`$ and reduce again. Each charged denominator falls from $`B_v`$ to $`B_v/p`$, contributing $`(B_v/p)^{-1/2}`$ to that load. The contributions of each row sum to less than four by geometric decay in reverse. Thus

```math
\log P\le4K/\lambda < b/100.
```

The process terminates. All initially presented rows now have integral coefficients of norm at most $`H_0=e^{2b}`$ over $`D'`$.

**Step 9 [8, OBJ_COMPLETION_COST].** For outsiders take sizes $`z_v=\|b_v\|_1/B_v`$ if recorded and $`+\infty`$ otherwise. There exists $`H_0\le H\le e^{3b}`$ such that, writing $`l=\#\{v:z_v>H\}`$,

```math
\sum_{z_v>H} H/z_v\ \le\ l/(10^5 dn).
```

Indeed move from $`H_0`$ through the sorted larger sizes until the inequality holds. At each failed step let $`S`$ be the sum and $`S'`$ its value at the next size $`H'`$ after dropping one entry (ties can be processed individually). Then $`H'/H=(1+S')/S`$. The sums telescope, giving total growth at most

```math
\prod_{j=1}^K(1+10^5dn/j)\le(10^6dn/K)^K<e^b
```

since multiplying the ratios gives $`(1+S_{\mathrm{final}})/(1+S_{\mathrm{initial}})\le1`$ times the product of $`(1+1/S)`$ at failed steps. Here the final sum is at most the initial one by the stopping rule. Infinite entries need never be processed.

**Step 10 [6–9, THM_GAIN55, THM_ROOT_EQUALITY].** Select the initially represented rows and recorded outsiders with $`z_v\le H,\ B_v=1`$. The $`s\ge n-K`$ selected integral coefficient rows $`a`$ have norm at most $`H`$, are distinct up to sign and represent the corresponding $`D'v`$ on $`g`$. On the $`r`$-torus they have clearance at least $`1/s`$, strictly greater when $`s=n`$. Indeed [Root Equality](THM_ROOT_EQUALITY.md) Step 15 leaves only the possibility of a line with more than $`s/2`$ rows. This line has fewer than $`0.51n`$ rows by Steps 6–7 and $`H<A`$. Its own clearance is strictly above $`1/s`$ by [THM_GAIN55](../claims.jsonl), since $`0.5275/(0.51n)>1/s`$.

For $`s=n`$ this strict gap above $`1/n`$ is at least $`(2n(2nH)^r)^{-1}`$. Maximize clearance in $`[0,1]^r`$ with fixed integer offsets, using a vertex in the variables of the torus and clearance. The denominator is at most $`(r+1)! H^r\le2(2nH)^r`$ by Cramer's rule.

**Step 11 [10].** About a maximizing point take a lifted cube $`Q`$ of side

```math
w=\begin{cases}
  (n-s)/(100n^2H), & s<n,\\
  e^{-5db}, & s=n.
\end{cases}
```

Then $`w\ge e^{-5db}`$. At every $`x\in Q`$ all selected distances exceed $`\delta`$ by Steps 7 and 10. For a recorded outsider with $`z_v\le H`$ and $`2\le B_v\le1000K`$, test the phase

```math
b_v\cdot (x+y)/B_v
```

at the center of $`Q`$ against the bad closed arc of radius $`2/n`$, using residue vectors $`y`$ modulo $`M=L_{1000K}\le e^{3000K}`$. With uniform $`y`$, Step 2 gives a set $`F`$ of surviving residues of density at least $`2^{-K}`$. Every survivor clears these outsiders at every $`x\in Q`$ since the variation costs at most $`Hw`$. For the full small and large load list in Step 2 use the recorded outsiders with $`z_v\le H,\ B_v>1`$.

**Step 12 [7–11, LEM_RELATIVE_WIDTH].** Sample $`t`$ uniformly on $`[0,D'M]`$, hence still uniformly modulo one. Require $`X=gt/(D'M)\bmod1`$ to lie in

```math
U=\bigcup_{y\in F}(Q+y)/M,\qquad u=|U|=|F|(w/M)^r.
```

These cubes are disjoint modulo one. All selected and small-test rows clear, because their denominators divide $`M`$. Compare each remaining outsider separately via the joint circle $`T`$ of $`(X,vt)`$ in dimension $`r+1`$. Put $`T_0=e^{10db}`$. If no nonzero integral relation of $`\ell_1`$ norm at most $`T_0`$ annihilates $`T`$, take $`J`$ the full torus. Otherwise take $`J`$ the connected kernel of one such primitive relation. All short relations are proportional since the last coefficient is nonzero by Step 7, and elimination between two costs at most $`2T_0^2`$.

Haar on $`T`$ and on $`J`$ can be coupled at sup distance $`\le e^{-9db}=\eta`$. Indeed a nonzero dual on $`J/T`$ of quotient norm below $`T_0/2`$ lifts, by [Profile Height](THM_PROFILE_HEIGHT.md) Steps 2–3, to an independent relation of norm below $`T_0`$ by rounding the real multiple of the primitive relation. With no relation chosen no rounding is needed. Thus the covering radius in that quotient is at most $`2^{r+1}/T_0`$. Draw a uniform point of $`J/T`$, lift by a representative of that radius, and add an independent Haar point of $`T`$. The lift can be taken measurably by a bounded fundamental domain and finitely many polyhedral choices. The same comparison for $`X`$ alone uses Step 7.

**Step 13 [12].** Under comparison with $`J`$, $`X`$ is uniform. Enlarging or shrinking each cube by $`\eta`$ in every direction costs at most $`u/100`$ in total by $`(1\pm2M\eta/w)^r`$ and Step 7. For upper bounds use enlarged cubes **also for the probability of each hit**, always integrating inside those cubes to avoid an additive error per speed. The true mass with $`X\in U`$ is at least $`0.99u`$. On the comparison side, conditional on enlarged cubes, $`x`$ is uniform in the enlarged $`Q`$ and $`y`$ uniform on $`F`$, independently. We can bound a true bad test on $`v`$ using radius $`2/n`$ on its comparison phase.

In the full-torus case the conditional hit probability is at most $`4/n`$. Otherwise a primitive short relation $`(a,h)`$ gives $`D(PMh)v=-a\cdot g`$. Thus the outsider is recorded. The kernel is given by the reduced slope $`Mb_v/B_v`$. On conditioning on $`x,y`$, the last phase is uniform on

```math
b_v\cdot(x+y)/B_v+
  \tfrac{1}{B_v/(M,B_v)}\mathbb Z\bmod1.
```

Indeed $`|h|=B_v/(M,B_v)`$ by primitivity. This is also the law obtained by extending $`y`$ uniformly from its residue class modulo $`M`$ to all additional needed digits.

**Step 14 [9,11–13].** For recorded kernel cases with $`z_v\le H`$, necessarily $`B_v>1000K`$, and Step 2 bounds their sum by $`1/50`$ even at fixed $`x`$. For $`H<z_v<\infty`$ integrate in the largest coefficient coordinate of $`x`$. Its phase runs over an interval of length at least $`w z_v/d`$. Thus the cost is at most $`(4/n)(1+d/(w z_v))`$ by complete periods and a remainder. When $`l>0`$ the sum of the extra costs above $`4/n`$ is at most

```math
\frac{4d}{n w H}\frac{l}{10^5dn}\le 1/200
```

since $`n-s\ge l`$. Thus the true mass avoiding every hit is at least

```math
0.99u-1.01u(4K/n+1/50+1/200)>u/2\ge e^{-200n}
```

using $`u\ge2^{-K}w^r`$ and Step 7. This proves Step 1.

[Steps 15–19 extend this to arbitrary rank and give the exact checks.](THM_PRESENTATION_BUDGET.md)
