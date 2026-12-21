# Choosing the comparison and projection primes

[Main results and proof index](README.md)

Fix a finite nonempty list of $`b`$ represented classes, in the notation of [the projection estimate](projection.md#1-candidates-with-rational-vertical-coordinate). Work along a subsequence with all indicated extractions. An empty list needs no changes of density or primes.

## 1. A common order

For each fixed prime $`p`$, stabilize the weak order of the finitely many valuations $`m_i(p)`$, ordering ties by the original class numbers. There is a set of primes $`\mathcal P`$, an ordering $`1,\ldots,b`$ of the classes and a sequence of cutoffs $`P_n\to\infty`$ such that

```math
m_1(p)\le\cdots\le m_b(p)\quad (p\in\mathcal P),\qquad
H_n:=\sum_{p\in\mathcal P,\ p\le P_n}1/p
  \ge c\log\log P_n \tag{1}
```

for some $`c>0`$. The order assertion for each fixed $`p`$ concerns all sufficiently large $`N`$. Indeed the finitely many possible weak orders partition the primes, and the harmonic sum over all primes up to $`P`$ is at least $`\log\log P-O(1)`$ by the Euler product bound for the harmonic series. Take a recurring largest class of this partition. In what follows write $`\mathcal C_n=\mathcal P\cap[2,P_n]`$.

The following elementary property of (1) will allow us to compare the same statistic at different real scales. If $`\mathcal B_n\subset\mathcal C_n`$ has reciprocal sum $`o(H_n)`$, then for every fixed $`0<\delta<1/2`$ and all sufficiently large $`n`$ there are primes $`p<q`$ in $`\mathcal C_n\setminus\mathcal B_n`$ with

```math
a_\delta \le \log(q/p)\le\delta \tag{2}
```

for a fixed $`a_\delta>0`$. In fact partition the log coordinate into intervals of length $`\delta`$. If there is no such pair, the retained primes in each interval lie in a subinterval of length at most $`a_\delta`$. For fixed small $`a>0`$ the primes of $`[X,e^a X]`$ have reciprocal sum

```math
\ll a\log(1/a)/\log X
```

for sufficiently large $`X`$ depending on $`a`$. To see this set $`m=\lceil e^a X\rceil`$ and $`k=m-\lfloor X\rfloor+1`$. Every such prime divides $`\binom{m}{k}`$ since $`k<X`$ and $`m-k<X`$, and $`\log\binom{m}{k}\le k\log(em/k)`$. Summing over the log intervals gives a total at most

```math
O_{\delta,a}(1)+O\big(\delta^{-1}a\log(1/a)\log\log P_n\big).
```

Taking $`a=a_\delta`$ small enough contradicts (1).

## 2. Sparse pair signatures

Encode each sparse label $`v\in W`$ by the bits

```math
\sigma_{i,p}(v)=1_{\{\nu_p(v)>m_i(p)\}},\qquad
1\le i\le b,\quad p\in\mathcal P.
```

These bits lie in a compact countable product $`\Omega`$. Let the measures giving mass $`1/N`$ per label tend to $`\lambda`$ on this space. Thus the ordered pair law, with mass $`1/N^2`$ per pair, tends to $`\Lambda=\lambda\otimes\lambda`$. The sets

```math
B_{i,p}=\{(\sigma,\tau):\sigma_{i,p}=\tau_{i,p}=1\}
```

are rectangles. Their interpretation is exactly $`p^{m_i(p)+1}\mid\gcd(v,w)`$.

Pass to a further subsequence in $`n`$ on which for each $`i`$ the functions

```math
H_n^{-1}\sum_{p\in\mathcal C_n}p^{-1}1_{B_{i,p}}
```

have a weak $`L^2(\Lambda)`$ limit $`h_i`$. These functions are between zero and one, hence so is $`h_i`$. Set $`T_i=\{h_i>0\}`$. In particular

```math
H_n^{-1}\sum_{p\in\mathcal C_n}p^{-1}
\Lambda(B_{i,p}\setminus T_i)\to0. \tag{3}
```

Choose sets $`T_{i,n}`$ given by finite Boolean combinations of cylinder rectangles with $`\Lambda(T_i\triangle T_{i,n})\le1/n`$. This approximation uses only density of the algebra of cylinders for the finite Borel measure. We always use these finite sets on the original label pairs. Accuracy can be tested in the limit because all finite cylinders are clopen.

## 3. Projection choices after the windows

Fix a tolerance $`\xi>0`$. For each $`i`$ we can choose at most $`L_i(\xi)`$ distinct primes of $`\mathcal P`$ satisfying

```math
\Lambda\left(T_i\setminus\bigcup_{p\in\mathcal P_i}
  B_{i,p}\right)<\xi. \tag{4}
```

Each next prime can be taken arbitrarily large and outside any specified set of finite reciprocal sum, even if the exclusions depend on all previous choices. The bounds $`L_i(\xi)`$ are independent of those exclusions. Indeed choose $`\tau_i>0`$ with $`\Lambda(0<h_i<\tau_i)<\xi/2`$. Any remaining subset $`E\subset T_i`$ of measure at least $`\xi`$ satisfies $`\int_E h_i\,d\Lambda\ge\tau_i\xi/2`$. Thus the primes with $`\Lambda(E\cap B_{i,p})\ge\tau_i\xi/4`$ have divergent reciprocal sum by weak convergence and (1). Select one and delete that rectangle from $`E`$. This procedure uses at most $`\lceil 4/(\tau_i\xi)\rceil`$ primes. Use one additional prime if necessary to keep the set nonempty, increasing $`L_i(\xi)`$ by one.

Make these selections anew at each fixed $`n`$, in class order after the comparison primes, the time multipliers, the rational vertical denominators and the marker windows have been fixed. Use the exclusions of [Projection §3](projection.md#3-choosing-the-congruences) at each choice, updating the good sets of later classes. Take the primes as large as needed for the bounds there, and different from all earlier choices and from the comparison primes.

## 4. Partitioning the pairs

Begin with all pairs in the residual set $`E_{1,n}`$. At stage $`i`$ use the following disjoint sets.

```math
\begin{aligned}
  E_{i+1,n}&=E_{i,n}\cap\bigcup_{p\in\mathcal P_i}B_{i,p},\\
  L_{i,n}&=(E_{i,n}\setminus E_{i+1,n})\setminus T_{i,n},\\
  D_{i,n}&=(E_{i,n}\setminus E_{i+1,n})\cap T_{i,n}.
\end{aligned}
```

The first set is sent to the next stage by the shifts in [Projection §2](projection.md#2-the-projection-estimate). It is the disjoint union of at most $`L_i(\xi)`$ pieces assigned to individual primes by first membership. The last set costs $`\Lambda(D_{i,n})\le\xi+1/n`$ by (4). On the middle set we have by (3)

```math
H_n^{-1}\sum_{p\in\mathcal C_n} p^{-1}
\Lambda(L_{i,n}\cap B_{i,p})\to0. \tag{5}
```

The sets $`L_{i,n}`$ admit uniform approximation by boundedly many rectangles, with bounds allowed to depend on $`\xi`$ and the approximation accuracy. In fact for $`\eta>0`$ first take $`n`$ large and replace $`T_{i,n}`$ by one fixed cylindrical approximation to $`T_i`$ within $`\eta/2`$. This costs at most $`\eta`$ in $`\Lambda`$. The other membership tests involve at most $`\sum_k L_k(\xi)`$ rectangles. Expanding the finite Boolean combination gives a disjoint union of a bounded number of rectangles.

In particular we choose $`\xi`$ once before sending $`n\to\infty`$. The complexity of the projection sets remains bounded in this limit, while the errors in (5) go to zero.
