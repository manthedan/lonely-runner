# Isolating the strong Fourier values

[Main results and proof index](README.md)

## 1. Positive majorants

Apply [amplification §2](amplification.md#2-statement-of-amplification) with $`Y=X`$ to the restriction in which all labels in the core belong to the [sets of (9)](sets.md#1-a-cover-in-each-role). Remember that the two endpoints of a path now use the same role. Choose one equation for each of the stated distinct values of $`|c|`$ at each start. Choose one set $`A_i`$ in (9) for each of the three labels, retaining at least $`N^2 X N^{-o(1)}`$ of these equations, since there are only $`N^{o(1)}`$ sets to choose from. In particular the three chosen sets satisfy (3) and (5).

Write $`\mathcal C`$ for the set of signed coefficient triples of the retained equations. Take an integer $`L=X N^{o(1)}\ge X`$ bounding their absolute coefficients, so

```math
1\le |a|,|b|,|c|\le L,\qquad |b|,|c|\ge X N^{-o(1)},\qquad
(b,c)\le N^{o(1)}. \tag{13}
```

For any one of the sets $`A=A_i`$, let $`k`$ tend to infinity so slowly that $`k\log H=o(\log N)`$. With counting measure on the integers and $`\nu_A`$ uniform probability on $`A`$, put

```math
f_A=\mathbf 1_{A-kA} *\nu_A^{*k}.
```

Here $`kA`$ is the sum of $`k`$ copies. We have $`f_A=1`$ on $`A`$, $`f_A\ge0`$, and

```math
|\widehat f_A(t)|\le |A-kA|\,|F_A(t)|^k\le N^{1+o(1)}|F_A(t)|^k
```

by (9) and its sumset consequence. Use positive sign for Fourier sums.

Replace all three indicators by these majorants in counting all equations with coefficients in $`\mathcal C`$. The count is at least $`N^2 X N^{-o(1)}`$ by positivity and distinctness, and equals

```math
\sum_{(a,b,c)\in\mathcal C}\int
\widehat f_{A_1}(at)\widehat f_{A_2}(bt)\widehat f_{A_3}(ct)\,dt.
```

Take $`\varepsilon_N=10/k`$ with $`k`$ nondecreasing. The part where some corresponding unsigned multiplier fails the test for $`S_i(t)`$ in the statement is bounded in absolute value by $`O(L^3 N^{3-10+o(1)})`$. The lists of multipliers have positive indices since changing sign conjugates the sums. Consequently the count $`J(t)`$ of coefficient triples in $`\mathcal C`$ with all three unsigned multipliers in their respective $`S_i(t)`$ satisfies

```math
\int J(t)\,dt\ge (X/N) N^{-o(1)}. \tag{14}
```

## 2. A multiplier estimate for two lists

For any two of the chosen sets use

```math
R(m,n)=\frac{\max(m,n)}{(m,n)}\quad(m,n>0).
```

For each fixed $`0<\tau<\beta`$ there exists $`\sigma(\tau)>0`$ such that

```math
\int\#\{(m,n)\in S_i(t)\times S_j(t): R(m,n)\ge N^\tau\}\,dt
  \le (X/N)N^{-\sigma(\tau)}. \tag{15}
```

Otherwise one dyadic range of $`R`$ contributes at least $`(X/N) N^{-o(1)}`$ along a subsequence. The unweighted Fourier sums divided by $`N`$ on these sets differ from the $`F_{A_i}`$ by factors $`N^{o(1)}`$. Thus the sum of the integrals of the squared products at the specified multipliers is at least $`(L/N)N^{-o(1)}`$. Apply [the inverse for summed squares](../paired-peaks/README.md#2-a-quantitative-inverse-for-the-summed-squares) there with multiplier bound $`L`$ and parameter $`\alpha=0`$. The parameter called $`\tau`$ there can be taken arbitrarily small and fixed below $`\tau/2`$ here. The support is polynomial and $`L`$ lies between the required fixed powers. We obtain progressions of length $`\le N^{1+\xi}`$ capturing at least $`N^{1-\xi^2}`$ labels with arbitrarily small fixed $`\xi>0`$. Diagonalization contradicts [the progression exclusion](arcs.md#2-counting-angles).

## 3. The lower endpoint

Take a dyadic range for each of the three nonzero counts $`|S_i(t)|`$, retaining (14) up to subpower factors on a set of angles $`\Omega`$. Along a further subsequence write

```math
|S_i(t)|=X^{s_i+o(1)},\qquad 0\le s_i\le1
```

uniformly there. Since $`J(t)\le8\prod_i |S_i(t)|`$ this gives (4).

We claim $`s_i>0`$ for all $`i`$. First $`s_1=0`$ is impossible by (13) and (15) on the two other multipliers with $`\tau=\beta/2`$. Suppose $`s_2=0`$ and take $`0<\tau'<\min(\beta/3,\sigma(\beta/2)/4)`$. For triples with $`R(|a|,|c|)\ge N^{\tau'}`$ apply (15) to that pair with $`\tau'`$.

Otherwise a fixed $`|c|`$ allows at most $`N^{2\tau'}`$ values $`|a|`$, by the reduced ratio. Apply (15) on the last two multipliers with $`\tau=\beta/2`$ and absorb this loss. These two bounds contradict the integral on $`\Omega`$. The proof for $`s_3=0`$ interchanges the last two roles.

## 4. The upper endpoint

If $`s_i=1`$, at every $`t\in\Omega`$ we have, for $`A=A_i`$,

```math
\sum_{|m|<2L}(1-|m|/(2L))|F_A(mt)|^2\ge L N^{-o(1)}.
```

This sum is the average over $`v,w\in A`$ of the Fejér kernel of length $`2L`$ at $`t(v-w)`$. The kernel is at most a constant times

```math
L(1+L\|t(v-w)\|)^{-2}
```

by the finite geometric sum. At fixed $`w`$ split around $`tw`$ into arcs of length $`1/L`$ and sum the convergent weights. Some arc of length $`1/L\le1/X`$ must contain $`tv`$ for at least $`|A| N^{-o(1)}=N^{1-o(1)}`$ values of $`v`$. Thus (5) gives

```math
\int_\Omega J(t)\,dt
  \le 8 L^3 N^{-1-\delta} X^{-4/5}.
```

This saves a fixed power over (14) by $`3\beta<\delta`$, a contradiction.
