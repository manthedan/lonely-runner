# 9. Completing the ordinary grid

1. For completeness we give the last integer argument from Half Interval §§4–6 (repository file archive/legacy/half-interval/half.md), 18 December 2026, in the notation above. After [Upper §5](upper.md), all mass one is at $`b=1`$. In (13) let $`r=M`$ be the nearest integer to $`U>1/2`$. If $`g<M`$ then $`g t\le M-1`$, impossible as $`2U-M>M-1`$. Thus $`M\mid J`$ throughout the tail and $`J/M`$ is odd if $`U>M`$.

2. In the half test use $`d=1-y`$, $`0<d<1/2`$. Since $`\gamma`$ is a unit, the divisibility just proved forces $`m=0`$ below $`M`$ and $`m=M`$ above it. Thus (10) reads

```math
C(d,\alpha)+H(d,\alpha+\gamma)=1,
```

where $`C`$ sums the former columns $`f_1(M(1-d),M\alpha)`$ in their eligibility bands and $`H`$ the latter $`f_1(M(3/2-d),M(\alpha+\gamma))`$. They are binary by distinct slopes, and $`H`$ vanishes on even inputs. For almost every $`d`$ translates of $`H`$ by almost every unit are equal in additive $`L^1`$, hence by continuity this holds for all units. Differences of units exhaust $`2Z`$, by choosing residues prime by prime. Consequently $`H,C`$ depend only on parity in their index. The slope is zero on odd $`\alpha`$, and on even $`\alpha`$ it is zero for $`0<d<D`$, one for $`D<d<1/2`$, with some $`D\in[0,1/2]`$ by Anchors §6.

3. Suppose $`D<1/2`$. Choose $`0<t<1/2-D`$, also $`t<D`$ if $`D>0`$. Choose an interval $`I`$ compactly inside $`(D,D+t)`$. Use $`x=1/2+t,\ z=1^+`$ and $`d\in I`$, $`\alpha=L\alpha'`$ with $`\alpha'`$ additive and $`L=2\operatorname{lcm}(1,\ldots,T)`$. This is an absolutely continuous restriction of the unit-order test. The $`z`$ limit is from above, central hits are excluded. Here one can use unit lifts, as only integer columns occur. A hit requires $`r\ge1,\ 0\le m\le r`$ by $`|r d-m x|<x`$ and $`d<x`$. The prefix is absent. If $`M=r`$, the divisibility $`r\mid J=r\alpha+m\gamma`$ with $`\gamma`$ a unit leaves only $`m=0`$ and $`m=r`$. The $`m=0`$ term is absent by $`d>D`$. The $`m=r`$ term requires $`r(x-d)<1/2`$, so $`d>t`$, and would give a forbidden upper term at depth $`d-t<D`$.

4. Otherwise $`M=r\pm1`$. At $`m=0`$ we have $`r d<x`$, so $`r`$ is bounded, $`M=r-1,\ U>M`$ and $`J/M=rL\alpha'/M`$ is even for large $`T`$, impossible. If $`m\ge1,\ M\le T`$ divisibility forces $`M\mid m`$. This is impossible for $`M=r+1`$, and for $`M=r-1`$ use $`1/2<rd-mx<(r-m)/2`$, giving $`m<M`$.

5. For the remaining terms put $`g=(rL,J)`$. The density of $`rL\alpha'+m\gamma`$ is at most $`g/\psi(rL)`$ and requires $`g\mid m`$, by the unit residue calculation. Summing $`1\le m\le r`$ thus costs $`r/\psi(rL)`$. The Jacobian from $`d`$ to $`U`$ cancels $`r`$. At $`x=1/2`$ bands $`R\le M<2R`$ have total profile mass at most $`1/R`$, since by (6),(10) they contribute only on $`d<1/(2R)`$ or $`d>1/2-1/(2R)`$. Since $`1/\psi(r)\ll r^{1/4}`$ and $`1/\psi(L)\ll\sqrt T`$ (majorize the odd prime factors by the product of $`1+1/(2j)`$ for $`1\le j\le T/2`$), the residual cost on $`I`$ is $`O(\sqrt T\sum_{j\ge0}(2^jT)^{-3/4})=o(1)`$. This contradicts the fixed length of $`I`$.

6. Hence $`D=1/2`$ and only slope zero remains. All exterior mass satisfies $`M\ge2,\ 0<M-U<1/2`$. If this width is at most $`w\le1/2`$, at $`x=1/2`$ all exterior contributions lie at $`d=(M-U)/M<w/2`$, so all holes of the template lie there too. At $`x=w/2,\ z=1^+`$ the full $`y`$-period requires length $`x`$. The ordinary terms $`(1/2<U<1)`$ give $`x`$ minus the entire mass of holes by (6), and the prefix contributes nothing. The total mass of exterior labels equals the mass of holes. Thus each exterior label must still pay at this order, requiring $`M-U<w/2`$. Iterate to obtain zero exterior mass, proving the claimed recovery.
