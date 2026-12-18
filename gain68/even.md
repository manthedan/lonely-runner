# The auxiliary mixed estimate with an even-pair correction

[Statement and proof map](README.md)

At $`\eta=.068`$, $`b=.081183`$, take the auxiliary profile of [the mixed estimate](force.md), with the regular high integer $`u`$ primary and regular low integer $`w`$ secondary after dividing by $`G`$. Then, for sufficiently large $`N`$ in the almost-cover argument,

```math
N^{-2}\sum_{u,w}R_{\mathrm{aux}}
  \le .375h\ell+.045\ell+.0127. \tag{M6}
```

In particular with $`\mu=1.068`$ and $`\ell>0`$ the auxiliary test as in (L3) gives

```math
z\ge\mu-\ell-
  \frac{.069068(\mu-\ell)+.068005+.045\ell+.0127}{.626\ell}. \tag{M7}
```

Its right side is concave in $`\ell`$, so take its minimum at the endpoints for a strip of positive $`\ell`$. Use the test on all speeds above $`4GN/3`$, including exceptions. Internal pairs cost at most $`1.001`$ after symmetrization and each outside partner costs at most $`1.001`$. Retain the mixed saving only on regular pairs. Retaining a simultaneous lower bound on $`C_L^+`$ subtracts that bound from the numerator in (M7).

## Even pairs

The normalized count $`q_2`$ of all speeds divisible by the next power of $`2`$ satisfies $`q_2<.364`$. Indeed use the [triple test](triple/README.md) at $`p=2`$ with $`k=.373328`$, taking $`\sigma=1`$ in the exceptional cost. At $`J=0,\eta`$, $`v=\eta-J`$, $`C'=0,v,\eta,\eta+v`$ and both $`q=.364,\eta+b+1/2`$ the difference after the allowance $`.000007`$ exceeds $`.000119`$. Concavity in $`q`$ and piecewise affinity in $`J,C'`$ give the claim without deleting weight. In particular the combined normalized counts of even $`u`$ and even $`w`$ total at most $`.364`$, since each gives a distinct speed divisible by that next power.

For $`g=\gcd(u,w)`$ take

```math
c_g=.375+.16\,\mathbf1_{2\mid g},\qquad
H_g(x,y)=(R_{\mathrm{aux}}(x,y)-c_g)_+.
```

The sum of the costs divided by $`N^2`$ is at most $`.375h\ell+.16(.364)^2/4`$, by the arithmetic-geometric mean inequality for the two even counts. This step uses counts before any deletions.

## The remaining excess

Repeat (M2) with $`g\le20`$, $`\psi_{30030}`$, tilt $`.045`$ and

```math
P=30030\operatorname{lcm}(1,\ldots,20)=30030\cdot232792560.
```

In detail put

```math
B_w(t)=\sum_{\substack{g\mid w\\g\le20}}
\psi_{30030}(w/g)\int_{4/(3g)}^\infty H_g(t/g,y)\,dy.
```

By the same counting of the admissible $`u/g`$ in each cell and the lows in each residue class, the normalized sum of $`H_g`$ for these $`g`$ is at most

```math
.045\ell+\frac1P\sum_{w\bmod P}\int_0^{4/3}(B_w(t)-.045)_+\,dt+o(1).
```

The smaller cost still permits exactly the same integration ranges. For $`g\le6`$, $`y\ge5`$ gives $`(1+.636x)/y\le (1+.636\cdot4/3)/5<.375`$. For $`g\ge7`$, $`x\le4/21`$ and a contributing term at $`y\ge2`$ requires $`y>4-3x`$, giving $`(1+.636x)/y<.375`$. Hence for these larger $`g`$ the support lies in $`2-3x<y<2`$.

[The finite calculation](check_even.cpp) uses the upper cells from the proof of (M2) with $`Q=1536`$ and $`1/(gQ)`$ mesh in $`x,y`$. It sums the 2,048 common $`t`$-bins over 7,776 classes $`d=\gcd(w,P)`$, of multiplicities $`\varphi(P/d)`$. Both $`g`$ and $`gp`$ for $`p\mid30030`$ divide $`P`$, so $`d`$ suffices to compute the coefficients. The resulting integral term is at most $`.006315`$.

For $`g>20`$ use the two triangles of (M3) with $`X=4/63`$, $`a=1-c_g(2-X)`$. At even $`g`$ one has $`a<0`$, so both positive parts vanish. At odd $`g`$ take $`c_g=.375`$, using

```math
\sum_{\substack{g>20\\g\ \mathrm{odd}}}\frac1{g^2}
  \le\frac12\int_{20}^\infty\frac{dx}{x^2}=\frac1{40}
```

by convexity on the intervals of length two centered on those odd integers. The tail adds at most

```math
.608\frac8{9\cdot40}\frac{a^2}{2(2-3X)}
  \left(\frac1{.4-.375X}+1\right)<.001025.
```

The limiting error can be absorbed since $`.16(.364)^2/4+.006315+.001025<.0127`$. This proves (M6).

## Replay

[The rational checks](check_even.py) verify the prime cap, tail and final constants. The pairwise profile inequalities for the triple test use its own verifier. The [launcher](verify.sh) includes these checks and the integral bound.
