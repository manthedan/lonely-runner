# A prime two modulo three in a large Fourier character

[Main results and proof index](../README.md)

The proof uses the [nested rank bound and continuous estimate](../axis/profile.md) from the prime-direction argument. It needs no finite truncation table from that argument. The short weighted sums below have a [rational checker](check.py).

## Result

Write $`G=\mathbf Z/n`$, assume $`7\mid n`$ and suppose every prime divisor belongs to $`\{7,13,19\}`$ or is at least 29. Fix a prime $`p=3k+2\ge29`$ dividing $`n`$, and suppose $`n\to\infty`$. Let $`A=-A\subseteq G`$ have no triple $`x,y,x+y\in A`$ with $`\gcd(x,y,n)=1`$. Suppose

```math
\mu A\ge\frac{p+1}{3p}-o(1),\qquad
|\widehat{1_A}(\chi)|\ge .14-o(1),\qquad p\mid\operatorname{ord}(\chi).
```

Use normalized counting measure for both density and Fourier coefficients. Then **eventually $`\operatorname{ord}(\chi)=p`$**. Writing $`\chi=e^{2\pi i\psi/p}`$ for the resulting surjection $`\psi:G\to\mathbf F_p`$, we have

```math
\mu\left(A\triangle\psi^{-1}\{k+1,\ldots,2k+1\}\right)=o(1).
```

In particular, if the original density lower bound is $`(1+1/\ell)/3-o(1)`$ with fixed $`\ell`$ the least prime two modulo three dividing $`n`$, then $`p=\ell`$.

The result is also exact at a single order if the two lower bounds hold without errors. In this case the symmetric difference is empty. Repeated powers of $`p`$ in $`n`$ are unrestricted. The proof permits $`.139`$ in place of $`.14`$ throughout.

**Corollary for fixed $`\ell`$.** Under the stronger density bound $`(1+1/\ell)/3-o(1)`$ and the original Fourier threshold $`.14-o(1)`$, it suffices that the character order have *some* prime divisor two modulo three, possibly varying. Indeed any such $`p>\ell`$ gives

```math
\frac{1+1/\ell}{3}-\frac{1+1/p}{3}\ge \frac1{3\ell(\ell+1)}.
```

Thus on every sufficiently late index with such a $`p`$ the exact theorem at $`.139`$ applies. The asserted density $`\mu A=(1+1/p)/3`$ would contradict the stronger lower bound. So eventually the chosen prime equals $`\ell`$, and the sequential theorem applies.

## 1. Threshold rows and the two imported estimates

Let $`a=\nu_p(\operatorname{ord}(\chi))`$. Project away the subgroup $`P`$ of order $`p^{\nu_p(n)-a}`$, giving

```math
G\longrightarrow G_0=G/P\overset{\pi}{\longrightarrow}H,
  \qquad |\ker\pi|=p.
```

All prime tests descend to $`G_0`$. Call the prime simple if $`a=1`$, repeated otherwise. In the simple case use the product $`G_0=H\times\mathbf F_p`$, with the second coordinate the residue modulo $`p`$. In the repeated case use an arbitrary origin on each row, with a single generator of $`\ker\pi`$ as step throughout.

Write $`f(g)`$ for the density in the fiber above $`g\in G_0`$ and

```math
B_x(t)=\{g\in\pi^{-1}(x):f(g)>t\},\qquad r(x,t)=|B_x(t)|.
```

Use independent uniform $`x\in H`$ and $`0<t<1`$. Labels $`x,y`$ are partners when $`\gcd(x,y,|H|)=1`$. In a zero-sum of three labels, this condition is independent of the chosen pair. At such labels, a zero-sum upstairs in $`G_0`$ is forbidden unless $`p`$ is simple and all three vertical coordinates vanish. The word forbidden here refers to a primitive zero-sum, whose three entries cannot lift to a zero-sum in $`A`$.

Take a subsequence so the simple or repeated status is fixed and the finitely many rank frequencies and their conditional means modulo seven converge. In §§1–3 write

```math
x_i=\lim\Pr(r\ge i+1),\quad 0\le i<p,\qquad x_p=0,\qquad
M=\sum_{i<p}x_i\ge k+1.
```

For the exact theorem use the actual frequencies. Put $`L_Q(s)=\min(Qs-1,(Qs-1)/(Q-1))`$. We use two estimates.

1. If $`0\le i\le j\le h<p`$, $`i+j+h\ge p`$ and $`x_j\ge1/5`$, then

```math
L_{12}(x_i)+L_{12}(x_j)+L_{12}(x_h)\le1. \tag{1}
```

2. Writing $`l=\#\{i:x_i\ge1/5\}`$, we have $`l\le 2k+2`$.

Here are the hypotheses and modifications for these imports. In [the threshold proof](../axis/hidden/project.md#1-rank-bounds), take the highest $`i+1,j+1,h+1`$ densities in three partner rows of sum zero. If all the indicated densities are positive, their three top sets contain a forbidden triple. Their sizes sum to at least $`p+3`$, so this follows from Cauchy–Davenport even if a single possible representation is exempted. Indeed, remove the exceptional point if present from any set of size at least two, leaving three nonempty sets of total size at least $`p+2`$. A fixed carry can be absorbed at a repeated prime. The three fibers of a forbidden triple avoid the prescribed sum in $`P`$. Their densities, and hence the three respective minima on the top sets, satisfy the sum bound one for $`L_{13}`$ by [averaging the hidden digits](../../coprime-sparse-seven/rank.md#1-stronger-rank-averaging-without-exceptions). A zero minimum already gives the bound. The three sorted density functions on $`H`$ are even and nested, with means tending to $`x_i,x_j,x_h`$. Average down to the bottom digit of seven using [the rank lemmas](../../coprime-sparse-seven/rank.md#2-applying-rank-estimates). Tested primes besides seven are at least thirteen and untested digits occur only at primes at least seven. Apply [the folded calculation](../axis/profile.md#2-a-rank-estimate-through-seven) to the seven conditional means, taking limits before imposing the median cutoff. This gives (1) with the unchanged certificate.

For the second estimate, the character is nontrivial on $`\ker\pi`$ after projection. Integrating the rowwise consecutive-root bound over $`t`$ gives

```math
F_p=\sum_{i<p}x_i\frac{\sin(\pi(i+1)/p)-\sin(\pi i/p)}{p\sin(\pi/p)}\ge .14.
```

If $`l\ge2k+3`$, the hypotheses of [the continuous estimate](../axis/profile.md#3-excluding-a-long-initial-segment) hold. Every triple of ranks summing to $`p`$ has median below $`l`$, and the interpolated function $`S`$ there equals one up to $`2/3`$, since $`\lceil2p/3\rceil=2k+2`$. The interpolated mass now satisfies $`\alpha\ge(k+1-1/2)/p=1/3-1/(6p)`$. Thus that estimate gives, for $`0\le b<1.43`$,

```math
F_p\le\frac{.095+(1+b/3)/(2p)}{1-(\pi/p)^2/6}<.121
```

at $`p\ge29`$, a contradiction. These imports use the 96 folded cases and the first line of the continuous certificate only. Both are independent of the residue class of $`p`$.

## 2. A short rank calculation

Under the index and median hypotheses of (1), writing the three entries as $`u\ge v\ge w`$, we have

```math
\begin{array}{rl}
  u+v+w\le 7/6 & (w\ge1/12),\\
  u+v+11w\le2 & (w\le1/12),\\
  u+v+(31/6)w\le2 & (w\le1/5).
\end{array} \tag{2}
```

The third follows from the first two.

First $`l\ge k+1`$. If $`1\le l\le k`$, pair the last $`2(l-1)`$ ranks $`p-2i,p-2i+1`$ with $`(i,i),(i-1,i)`$ respectively for $`1\le i<l`$. The third line bounds their combined mass by at most $`24/31`$ times the deficit from one on the first $`l`$ ranks. Hence $`M\le l+(p-3l+2)/5\le k+4/5`$. The case $`l=0`$ is immediate.

Put $`t=l-k`$, so $`1\le t\le k+2`$. For any $`0\le e\le k`$ such that $`p-2e\ge l`$, apply the same pairing for $`1\le i\le e`$. For $`e>0`$ the deficit at $`e`$ is used three times, the others at most four. Thus

```math
M\le e+\frac{18}{31}+\frac{13}{31}x_e+\sum_{i=e+1}^{p-2e-1}x_i. \tag{3}
```

This also holds for $`e=0`$ by $`x_0\le1`$.

**Excluding $`t\ge8`$.** Set $`e=k+2-t`$, $`m=2t-3`$. The indices $`e+1,\ldots,l-1`$ have length $`m`$ and center $`k+1`$. Their mean is at most $`7/18`$. Indeed for an odd list of length $`2s+1`$ the three permutations

```math
i,\quad j=(i+s)\bmod(2s+1),\quad 3s-i-j
```

have constant sum $`3s`$. The last list runs through even and then odd indices in reverse order. Applying these to the indicated block gives rank sums $`3k+3`$, so use the first line of (2).

The same mean bound holds on adding $`x_e`$ with weight $`1/2`$. Apply the odd permutations to $`2m+1`$ entries indexed by $`0\le i\le2m`$, with rank $`e+\lceil i/2\rceil`$. Each triple has rank sum at least $`3e+\lceil3m/2\rceil=3k+2`$. Only $`x_e`$ occurs once, with every other rank occurring twice. By interpolation we can use weight $`13/31`$ on $`x_e`$. In (3) the remaining $`t-2`$ entries beyond this block are at most $`1/5`$ each. Consequently

```math
M-(k+1)\le \frac{13}{30}-\frac{t}{45}-\frac{13}{31}\frac{11}{18}\le -\frac1{1395},
```

impossible.

**Excluding $`x_{k+2}\ge1/12`$.** Suppose this inequality holds. Put $`y_i=x_{k+i}`$ and choose $`K`$ below. In each case $`e=k-K`$ obeys (3), giving

```math
W_K=\frac{13}{31}y_{-K}+\sum_{i=-K+1}^{2K+1}y_i\ge K+\frac{13}{31}. \tag{4}
```

Write $`R(a,b)`$ for $`y_a+y_b+y_c\le7/6`$, $`L(a,b)`$ for $`y_a+y_b+(31/6)y_c\le2`$, where $`c=2-a-b`$. All the pairs used have $`a\le b\le c`$ and $`b<t`$. The $`R`$ terms have $`c\le2`$ or $`c<t`$, and the $`L`$ terms have $`c\ge t`$. Thus they are valid by (2).

* For $`t=1`$, take $`K=1`$. From $`L(-1,0)`$, $`R(0,0)`$ and $`y_1,y_2\le1/5`$,

```math
W_1\le\frac{19}{31}+\frac{25}{31}\left(\frac7{12}-\frac{y_2}2\right)+y_1+y_2
  \le 1+\frac{13}{31}-\frac1{60}.
```

* For $`t=2,3`$, take $`K=2`$. Add the following inequalities with their displayed multiplicities, and add $`31y_3\le31/5`$.

```math
\begin{aligned}
  &18L(-2,-1)+9L(-2,0)+12L(-2,1)+9L(-1,-1),\\
  &57R(-1,1)+36R(0,0)+12R(0,1).
\end{aligned}
```

This gives $`93W_2\le2247/10<225`$.

* For $`4\le t\le7`$, take $`K=7`$. Add

```math
\begin{aligned}
  &6L(-7,-6)+6L(-7,-5)+L(-7,-1)\\
  &\quad+6L(-6,-5)+5L(-6,-2)+3L(-6,-1)+5L(-6,0)+6L(-6,1)\\
  &\quad+6L(-5,-5)+6L(-5,-4)+L(-5,-1)+3L(-4,-3),\\
  &23R(-4,3)+31R(-3,2)+22R(-2,1)+26R(-1,0)+R(0,1).
\end{aligned}
```

The left side minus $`31W_7`$ is

```math
(y_{-4}-y_{-2})+3(y_{-3}-y_{-2})+(y_0-y_1)
  +94y_3-31(y_4+y_5+y_6)\ge0.
```

The right side is $`1369/6<230`$.

All cases contradict (4). This proves $`x_{k+2}<1/12`$.

**The deficit.** Write $`D=\lim\mathbb E(k+1-r)_+`$, $`T_j=\lim\mathbb E(r-k-j)_+`$, $`d_j=x_{k+j-1}`$ for $`1\le j\le 2k+2`$, and $`d=1-x_k`$. Then $`D\le T_1=d_2+T_2`$. Use the second line of (2) for the pairs $`(i,i),(i-1,i)`$ for $`1\le i\le k`$, covering all ranks $`k+2`$ through $`p-1`$. Thus

```math
11T_2\le4D-d,\qquad 7D+d\le 11d_2.
```

If $`d_2<1/5`$ then $`D\le11/35`$. Otherwise $`x_k+2d_2\le7/6`$ by (2), whence $`7D\le11/12+(9/2)d\le11/12+(9/2)D`$. In either case

```math
D\le11/30. \tag{5}
```

## 3. No residual tail

Write

```math
\rho_x=\prod_{q\mid\gcd(x,|H|)}(1-1/q),
```

a product over primes. This is the fraction of partners of $`x`$. Uniformly in $`H`$,

```math
\mathbb E\rho_x^{-8}\le4. \tag{6}
```

Indeed the factors are independent by the Chinese remainder theorem. Each included prime contributes $`1+((q/(q-1))^8-1)/q`$ to the moment. The factors at $`7,13,19`$ are below $`1.35,1.07,1.03`$ respectively. The logarithm of the product over $`q\ge29`$ is at most

```math
\sum_{m\ge29}\frac8{m(m-1)(1-8/28)}=\frac25,
```

by $`(1+1/(m-1))^8\le e^{8/(m-1)}\le(1-8/(m-1))^{-1}`$. Use $`e^{2/5}\le5/3`$.

Fix $`2\le j\le2k+2`$ and put $`h=\min(j,k+1)`$. If a row at $`x`$ has at least $`k+j`$ entries at some threshold, choose any $`k+h`$ of its support points as a marker. On partners consider

```math
(y,t)\longmapsto(y+x,1-t),
```

preserving the uniform distribution and acting in finite cycles. Trim each threshold row to $`\min(r,k+1)`$ points, consistently at each state, for example in a fixed ordering of $`G_0`$. The marker plus a trimmed input cannot meet the trimmed output in a primitive solution. In fact, a fixed lift of the marker to $`A`$ would pair the other two fibers by translation, and the latter densities have sum greater than one. This is the complementary-threshold argument of [the projection note](../axis/hidden/project.md#2-complementary-thresholds-and-the-excess-estimate).

Adjacent trimmed rows have total size at most $`2k+4-h`$ by the row estimate from §1, with one less at a repeated prime since all zero-sums are forbidden there. An empty row gives the stronger bound by the cap. At equality in the weaker bound both sizes are at least $`k+3-h\ge2`$. The marker, the input and the negated output then have total size $`p+2`$, avoiding zero-sums except the possible all-zero vertical coordinates. As in [the partner-cycle proof](../axis/marker.md#1-partner-cycles), they must be arithmetic progressions starting at zero in the same direction. Indeed the sum of the two non-marker rows has size exactly the sum of their sizes minus one, at most $`p-2`$, by Cauchy–Davenport and the marker restriction. Vosper's theorem gives progressions, and the unique representation of zero as $`0+0`$ puts it at a common end. The marker is forced by the complement and zero.

After such an edge the marker and the output contain opposite nonzero entries. The next row must therefore omit zero, ruling out equality on the next two edges. Thus at most one edge in three attains the weaker bound. The partner average of the trimmed row sizes is at most $`k+5/3-h/2`$. Comparing with the cap on nonpartners, we obtain, with $`D_n=\mathbb E(k+1-r)_+`$ at the current order,

```math
\rho_x(h/2-2/3)\le D_n.
```

By (6), taking limits gives

```math
d_j\le4\left(\frac{6D}{3h-4}\right)^8. \tag{7}
```

For $`j=3,\ldots,2k+2`$ the sum of $`(5/(3h-4))^8`$ is at most

```math
1+\frac5{21}+(k+1)\left(\frac5{3k-1}\right)^8<2
```

by integral comparison and $`k\ge9`$. Consequently

```math
T_2\le8(6D/5)^8<.012
```

by (5). If $`d_2\ge1/5`$, then $`2d_2\le1/6+d\le1/6+D\le1/6+d_2+T_2`$, impossible. Thus $`D\le d_2+T_2<.212`$. Now (7) yields

```math
D\le T_1\le4(3D)^8+8(6D/5)^8.
```

At $`.212`$ the right side is below $`.108`$, so every positive $`D\le.212`$ is impossible by division by $`D`$. This proves $`D=T_1=0`$.

It follows that $`\mu A=(k+1)/p+o(1)`$. Moreover $`r(x,t)=k+1`$ with probability $`1-o(1)`$. Put $`U_x=B_x(1/2)`$, calling the label good if $`|U_x|=k+1`$. The bad proportion $`\delta`$ tends to zero, since a bad median forces a wrong size on at least half the thresholds. For a good median all rows of size $`k+1`$ at the same label coincide by nesting. Hence

```math
\frac1p\mathbb E_x\sum_{g\in\pi^{-1}(x)}|f(g)-1_{U_x}(g)|=o(1). \tag{8}
```

The left side is the normalized symmetric difference from the pullback of the median rows. The median rows are symmetric under simultaneous negation of label and row. They avoid every forbidden triple, since after fixing one entry's lift both other fibers have density above one half.

## 4. Aligned intervals

Here and below every estimate involving $`o(1)`$ has an exact counterpart when the bad fractions vanish. For a bad proportion $`\delta`$ call a label typical for this proportion if $`\rho_x\ge\delta^{1/100}`$. By (6) all but at most $`4\delta^{8/100}`$ labels are typical. If $`\delta=0`$, use all labels and note each finite product $`\rho_x`$ is positive.

Let $`S`$ consist of good labels typical for their bad proportion. We show that all $`U_x`$ for $`x\in S`$ are progressions of a common step, up to sign. Fix $`x,x'\in S`$, allowing equality. Choose three independent uniform labels $`v_1,v_2,v_3`$. Consider the nine labels

```math
v_i,\quad v_i+v_j,\quad v_i-v_j\qquad(i<j\text{ in the paired expressions}).
```

We require that the $`v_i`$ are pairwise partners, that each of the nine labels is a partner of both $`x,x'`$, and that all nine labels and their translates by $`x`$ and $`x'`$ are good.

To see existence, at each prime $`q`$ dividing either $`x`$ or $`x'`$ among the prime divisors of $`|H|`$, require the $`v_i`$ residues to be nonzero and distinct up to sign. The allowed proportion is

```math
(1-1/q)(1-3/q)(1-5/q)\ge(1-1/q)^{24}.
```

Use $`-\log(1-s)\le s/(1-s)`$ on the three terms, giving an upper bound $`(7/6+21/4+35/2)/q`$ for the negative logarithm, less than $`24/q`$. At the other primes the pairwise partner failures cost at most $`3\sum_{m\ge7}m^{-2}\le1/2`$ conditionally, by independence. So the requirements before goodness have probability at least $`(\rho_x\rho_{x'})^{24}/2`$, which exceeds $`27\delta`$ for sufficiently small positive $`\delta`$, and is positive at zero. Each of the 27 labels is unconditionally uniform, proving existence.

If $`p`$ is simple, some one of the nine rows must omit the vertical coordinate zero. Otherwise the three rows at $`v_i`$ occupy disjoint collections of signed pairs $`\{d,-d\}`$ of nonzero residues, since a common signed pair would give a forbidden solution with output zero at a sum or difference. Each collection has size at least $`(k+1)/2`$ because $`k`$ is odd. This is impossible since $`3(k+1)>p-1`$.

At a simple prime use such a zero-free label $`v`$, and at a repeated prime use any one of the nine. For $`u=x,x'`$ we have

```math
2k+1\le |U_u+U_v|\le p-|U_{u+v}|=2k+1.
```

These sums take place in a coset of $`\ker\pi`$ and Cauchy–Davenport and Vosper apply after translation. The common row $`U_v`$ thus gives a common step up to sign for $`U_x,U_{x'}`$. A progression of length $`k+1`$ in $`\mathbf F_p`$ has a unique step up to sign, since translation overlapping in $`k`$ entries is possible only for the two signed steps. This follows by counting overlaps of an interval of length $`k+1<p/2`$ with its translates.

Fix the resulting generator $`w\in\ker\pi`$. For $`x\in S`$ write

```math
U_x=a_x+[0,k]w,\qquad C_x=a_x+\tfrac{k}{2}w\in G_0,
```

using the inverse of two in the cyclic group. The centers lift their labels, and $`C_{-x}=-C_x`$. For partners $`x,y`$ with $`x,y,x+y\in S`$, the sum of the three rows at $`x,y,-x-y`$ occupies $`p-1`$ positions in $`\ker\pi`$, since $`3k=p-2`$. Its unique missing element is

```math
a_x+a_y+a_{-x-y}-w=C_x+C_y-C_{x+y}. \tag{9}
```

At a repeated prime this must equal zero. At a simple prime, if it differs from zero there is a unique representation of zero, necessarily by the three vertical zeros. Only the two endpoint sums of three intervals of span $`k`$ have unique representations. Hence the three rows all start at zero, or all end at zero, in the common vertical coordinate.

For the simple case write $`w=(0,d_0)`$ and $`C_x=(x,(kd_0/2)q_x)`$ where $`q_x\in\mathbf F_p`$. We have just proved

```math
q_x+q_y-q_{x+y}=0
  \quad\text{or}\quad q_x=q_y=-q_{x+y}=\pm1. \tag{10}
```

Call the second case exceptional. It has defect $`\pm3`$.

## 5. From partner equations to a homomorphism

We use the following elementary observation. Suppose $`V\subseteq H`$ has complement of proportion $`\epsilon=o(1)`$ and $`F:V\to K`$ takes values in a finite abelian group. Suppose

```math
F(u)+F(v)=F(u+v)
```

whenever $`u,v,u+v\in V`$ and $`u,v`$ are partners. Then $`F`$ agrees with a homomorphism on all but $`o(1)`$ of $`H`$. At $`\epsilon=0`$ the agreement is exact.

First extend arbitrarily outside $`V`$. For almost all pairs $`u,v`$ the three labels $`u,v,u+v`$ are in $`V`$ and typical for $`\epsilon`$. Seek $`s`$ such that the three pairs

```math
(v,s),\quad (u,v+s),\quad (u+v,s) \tag{11}
```

are partners, with $`s,v+s,u+v+s\in V`$. At each prime $`q\mid |H|`$ this excludes at most three residues of $`s`$, with one exclusion charged per fixed label divisible by $`q`$. For $`m\le3`$ the inequality

```math
1-m/q\ge (1-1/q)^{2m}
```

follows from $`-\log(1-m/q)\le m/(q-m)\le2m/q`$. Thus the partner conditions have probability at least $`(\rho_u\rho_v\rho_{u+v})^2`$, greater than the loss $`3\epsilon`$ for small $`\epsilon`$, also at zero. Adding and subtracting the three equations proves additivity for the original pair. Hence $`F`$ is additive except on a proportion $`\eta=o(1)`$ of all pairs.

For each fixed $`u`$, the function $`D_u(s)=F(u+s)-F(s)`$ takes the same value at $`s`$ and $`s+t`$ with probability at least $`1-2\eta`$ over independent uniform $`s,t`$. Apply the additivity test at $`(u+s,t)`$ and $`(s,t)`$. Since $`s,s+t`$ are independent uniform, the most frequent value $`\Phi(u)`$ has probability at least $`1-2\eta`$. For arbitrary $`u,v`$, the identity

```math
D_{u+v}(s)=D_u(v+s)+D_v(s)
```

gives $`\Phi(u+v)=\Phi(u)+\Phi(v)`$ by choosing $`s`$ with all three values most frequent. Finally $`D_u(s)=F(u)`$ with average probability $`1-\eta`$, so $`\Pr(\Phi(u)\ne F(u))\le3\eta`$. This proves the observation.

## 6. The exceptional triangles and the conclusion

Put $`\epsilon=\mu(H\setminus S)`$, and let $`V`$ be the labels in $`S`$ typical for $`\epsilon`$. Again $`V`$ has proportion $`1-o(1)`$.

If no exceptional triangle occurs entirely on $`V`$, apply §5 to $`F(x)=C_x\in G_0`$ there by (9). The homomorphism $`\Phi`$ obtained satisfies $`\pi\Phi=\mathrm{id}_H`$ since the two maps agree on a proportion greater than half. At a repeated prime such a section is impossible. Indeed a section would decompose the cyclic group $`G_0`$ as the direct product of $`H`$ and its subgroup of order $`p`$, whereas $`p\mid|H|`$. At a simple prime the vertical component of $`\Phi`$ vanishes because $`p\nmid |H|`$. Thus almost all centers have vertical coordinate zero.

Suppose instead that $`x,y,x+y\in V`$ give an exceptional pair. This requires $`p`$ simple. Let $`T`$ consist of all $`s`$ for which (11), with $`u=x,v=y`$, holds and $`s,y+s,x+y+s\in S`$. Write $`E(u,v)=q_u+q_v-q_{u+v}`$. The identity

```math
E(x,y)+E(x+y,s)=E(x,y+s)+E(y,s)
```

forces one of the other three defects to be nonzero. If $`E(x+y,s)`$ or $`E(y,s)`$ is nonzero, then $`q_s=\pm1`$. Otherwise $`E(x,y+s)`$ is nonzero, so $`q_{y+s}=q_x=q_y`$, giving $`q_s=0`$. We have shown $`q_s\in\{-1,0,1\}`$ on $`T`$.

For every $`u\in V`$ choose $`s,s+u\in T`$ with $`(u,s)`$ partners. To verify existence, impose the three partner conditions twice and the one new condition. Each prime divides at most one of $`x,y,x+y`$ because the pair is primitive. Hence at most three residues are excluded per prime. As in §5 the allowed fraction before membership in $`S`$ is at least

```math
(\rho_x\rho_y\rho_{x+y})^4\rho_u^2,
```

exceeding the loss of at most $`6\epsilon`$ for small $`\epsilon`$, also at zero. By (10), either $`q_u=\pm1`$ or $`q_u=q_{s+u}-q_s`$. Thus all $`q_u`$ on $`V`$ have integer representatives in $`[-2,2]`$.

Reduce these representatives modulo three. On every partner triangle in $`V`$ their integer defect is $`0`$ or $`\pm3`$, since it lies in $`[-6,6]`$ and has one of these values modulo $`p\ge29`$. The reductions satisfy §5 and the resulting homomorphism to $`\mathbf Z/3`$ vanishes because $`3\nmid|H|`$. The only multiple of three in $`[-2,2]`$ is zero, proving again that almost all centers have vertical coordinate zero.

We have proved simplicity and a common vertical progression with center zero on almost all labels. Its initial coordinate is $`-kd_0/2=(k+1)d_0`$ in $`\mathbf F_p`$. Thus (8) gives the required symmetric difference estimate for the surjection $`\psi_0(g)=d_0^{-1}(g\bmod p)`$.

To identify the original character, every Fourier coefficient changes by at most the symmetric difference in normalized measure. The transform of this pullback vanishes off the multiples of $`\psi_0/p`$. At a nonzero harmonic $`j`$ with $`|j|\le p/2`$ its magnitude is

```math
\frac{|\sin(\pi j(k+1)/p)|}{p|\sin(\pi j/p)|}.
```

At $`|j|=2`$ this is at most $`(\sqrt3/2)/(2\pi(1-(2\pi/29)^2/6))<.139`$, since $`(k+1)/p=(1+1/p)/3`$. At $`|j|\ge3`$ it is at most $`1/(3\pi(1-(3\pi/29)^2/6))<.109`$. Therefore $`\chi=e^{\pm2\pi i\psi_0/p}`$ eventually. Both signs give the same set.

All sequential arguments apply on any subsequence after extracting the indicated limits, so the conclusions hold on the original sequence. In the exact case all bad fractions and agreement errors vanish, giving equality of sets. Finally the density calculation and $`p\ge\ell`$ force $`p=\ell`$ under the stronger lower bound in the statement.

## Checks

Run the following from this folder with Python 3.10 or later.

```sh
python3 -IB ../axis/rank.py
python3 -IB ../axis/profile.py
python3 -IB check.py
```

Only the continuous estimate in the second command is used. The pre-existing checker also replays other cases from its own theorem. The present proof uses the new pairing and weighted sums in §2 for every $`p`$ in its range.
