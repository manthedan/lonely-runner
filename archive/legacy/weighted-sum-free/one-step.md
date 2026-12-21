# Going up one subgroup

We use the [interval and row lemmas](dense.md). For a sum-free set $`A`$ and any subgroup $`H`$ write

```math
x(H)=3|A\cap H|/|H|-1.
```

Fix $`p\equiv2\bmod3`$ prime, $`H=pL`$ in a finite abelian group $`L`$ with $`p\mid |L|`$. Suppose $`x(H)>0`$. Write $`\pi:H\to C_m`$ for its interval map, where $`m=3c-1`$, $`K=\ker\pi`$ and $`x(H)=(1-3\delta)/m`$.

**Lemma 3.** In either of the following situations,

```math
x(L)\le -x(H)/p. \tag{1}
```

* $`p\mid m`$.
* $`p\nmid m`$, $`p\ge5`$, and $`A`$ is not contained in the inverse image of $`I_m`$ under the extension of $`\pi`$ to $`L`$. Here the extension is given by $`g\mapsto p^{-1}\pi(pg)`$ in $`C_m`$.

## 1. A cyclic quotient of order $`pm`$

We first give the common calculation. In an ambient group $`B`$ with cyclic quotient $`C_{pm}`$ let $`f`$ be densities of $`A`$ in the fibers. The subgroup of labels of order $`m`$ has support exactly $`I_m`$ in its natural coordinate and total density sum $`c-\epsilon`$. We assume one of the following.

* $`p\mid m`$, $`m\ge5`$, $`\epsilon<1/3`$.
* $`p\nmid m`$, $`p\ge5`$, $`\epsilon<(p+1)/(3p)`$, and the full support has a point outside the middle third pulled back from $`C_m`$ by the projection extending the coordinate on the order-$`m`$ subgroup. For $`m=2`$ we also assume that the fiber of label one in that subgroup has density above $`2/3`$ on a coset of a subgroup of index a power of $`p`$ in the fiber group.

Then with $`N=pm=3k+1`$ we claim

```math
\sum_z f(z)\le k. \tag{2}
```

Let $`S=\{f>0\}`$, $`s=|S|`$. For $`0<t<1/2`$ take $`U=\{f>1-t\}`$, $`W=\{f>t\}`$ of sizes $`u,w`$. Then $`U\subseteq W\subseteq S`$ and $`U-W`$ avoids both $`S`$ and $`-S`$. This uses the fact that if three occupied labels form a sum, any two of their fiber densities sum to at most one, by fixing a point in the third fiber.

When $`U`$ is nonempty, $`U-W`$ contains zero. Its stabilizer meets $`S`$ nowhere. Every nontrivial subgroup of the order-$`m`$ group meets $`I_m`$, by taking the residue nearest the halfway point in that subgroup. In the first case every prime dividing $`pm`$ already divides $`m`$. Hence the stabilizer is trivial there. In the second case its only other possibility is the subgroup of order $`p`$. When this occurs, in the quotient of order $`m`$ the image of $`S`$ has at least $`c+1`$ members by the outside point. Kneser gives $`u+w\le p(m-(c+1)+1)=p(2c-1)\le 2k`$.

For trivial stabilizer, $`u+w+s\le N+1`$. The only way to have $`u+w>2k`$ is $`u=k,w=s=k+1`$. Then $`S`$ is sum-free. A triple meeting $`U`$ is impossible since $`W=S`$, and the sole remaining label cannot be zero. But $`S-S`$ must now be aperiodic. A nontrivial period could only be of order $`p`$ in the second case, when the image of $`S`$ would be sum-free and contain $`I_m`$ and something more, impossible since $`I_m+I_m=C_m\setminus I_m`$. Kneser would give $`|S-S|\ge 2k+1`$, too large to avoid $`S`$.

We have shown $`u+w\le2k`$ whenever $`U`$ is nonempty. Since $`\sum f=\int_0^{1/2}(u+w)\,dt`$, this proves (2) if $`s\le 2k`$. Suppose henceforth $`s>2k`$.

**First case.** For $`t\ge1/3`$, $`U`$ is nonempty. Integrating $`u+w\le s`$ up to $`1/3`$ and $`u+w\le N+1-s`$ thereafter gives at most $`(N+1+s)/6\le k`$, since at least $`m-c\ge3`$ labels are missing.

**Second case with $`m\ge5`$.** Some fiber has density greater than $`1-1/5`$ since $`\epsilon<2/5`$ and $`c\ge2`$. Thus from $`t=1/5`$ on we may use $`u+w\le N+p-s`$ by Kneser. Integration gives

```math
\sum f\le s/5+3(N+p-s)/10
  \le(7k+2+3p)/10\le k,
```

where $`3k=pm-1\ge 2+3p`$.

**Second case with $`m=2`$.** Write the quotient as $`C_p\times C_2`$. Call the two labels over each $`i\in C_p`$ a row. The zero row contains just one occupied label, of density $`1-\epsilon>3/5`$.

In any row where both labels are occupied their densities sum to at most $`1/2`$. In fact the difference set of the two occupied fibers misses the dense fiber in row zero. Write $`d`$ for the index of its period group in the fiber group, computed after identifying the fibers with translates of that group. The difference set occupies fewer than $`2d/5`$ period cosets. Thus $`d>2`$, and $`d=3`$ is excluded by the extra hypothesis. A full coset of index three meets the specified coset of index a power of $`p`$ in a third of its points. The density above $`2/3`$ prevents such a coset from being missed. For $`d\ge4`$, Kneser bounds the sum of the two densities by $`\lceil 2d/5\rceil/d\le1/2`$.

If $`s\le N-3`$ and some density exceeds $`2/3`$, the integral argument of the first case applies, since here $`S`$ meets the order-$`p`$ subgroup at the outside point. If every density is at most $`2/3`$, there are at least $`s-p\ge2`$ rows with both labels occupied, and the total is at most $`2p/3-2/6=k`$. Finally if $`s>N-3`$, all rows except row zero and at most one other have both labels occupied. A single occupied label in a nonzero row $`i`$ has density at most $`1/2`$ because its double is occupied in row $`2i`$. Thus $`\sum f\le1+(p-1)/2\le k`$. This proves (2).

## 2. The case $`p\mid m`$

Put $`Q=L/K`$, $`V=L/H`$, $`P=|V|`$. Thus $`pQ`$ is cyclic of order $`m`$ and $`V`$ is an elementary abelian $`p`$-group. Sending a row $`v\in V`$ to $`p`$ times a lift, modulo $`p^2Q`$, gives a surjection onto the order-$`p`$ group $`pQ/p^2Q`$. There are $`P/p`$ one-dimensional subspaces of $`V`$ outside its kernel, meaning those not contained in the kernel. Their nonzero parts partition the rows off that kernel.

For each such line its inverse image in $`Q`$ is cyclic of order $`pm`$. Indeed a lift of its generator can be adjusted by $`pQ`$ so that its $`p`$-multiple is a generator of $`pQ`$, since the initial $`p`$-multiple is nonzero modulo $`p^2Q`$. Use the given coordinate on $`pQ`$ to measure its middle third.

If $`m\ge5`$, (2) gives density sum at most $`(pm-1)/3`$ on the inverse image of each line. Subtract $`c-\delta`$ for the common row zero. The $`P/p`$ rows in the kernel contribute at most $`c`$ each by Lemma 2. In units of a $`K`$-coset the total is at most

```math
\frac Pp\left(\frac{pm-1}{3}-(c-\delta)+c\right)
  =\frac{Pm}{3}-\frac{P(1-3\delta)}{3p},
```

as required.

It remains to treat $`m=p=2`$. Write $`T_v`$ for the density sum in row $`v`$. In the kernel $`T_v\le1`$. Off the kernel each label doubles to the occupied label in row zero, so its density is at most $`\delta`$. If $`T_v\le\delta`$ everywhere off the kernel we are done. Otherwise pick such a $`v`$ with both labels occupied. Pair each kernel row $`w`$ with $`v+w`$. If $`T_w\le2/3`$, their combined contribution is at most $`2/3+2\delta\le1+\delta`$. Otherwise row $`w`$ has just one occupied label, since if it had two their difference would force both densities to be at most $`\delta`$. Translating that one label by points from both labels of $`v`$ bounds each density at $`v+w`$ by $`1-T_w`$. Use this bound for one and $`\delta`$ for the other, again giving $`1+\delta`$ for the pair. This yields (1).

## 3. The case $`p\nmid m`$

Use the extension $`\widetilde\pi`$ from the statement. For each subspace $`W`$ of $`V=L/H`$ let $`B_W`$ be its inverse image in $`L`$. We claim that whenever $`A\cap B_W`$ contains a point outside the extended interval, it satisfies

```math
x(B_W)\le -1/(pm).
```

Argue by induction on $`\dim W`$. The zero subspace has no outside point. Suppose the claim fails at $`W`$. Among the hyperplanes $`W'`$ of $`W`$ some $`B_{W'}`$ has $`x(B_{W'})>-1/(pm)`$. Indeed a uniform hyperplane samples the nonzero rows symmetrically and puts extra weight on row zero, whose excess is positive. By induction $`A\cap B_{W'}`$ lies in the extended interval. Its density there, measured in the $`m`$ fibers of $`\widetilde\pi`$ on $`B_{W'}`$, has sum $`c-\epsilon`$ with $`\epsilon<(p+1)/(3p)`$.

Now quotient $`B_W`$ by $`B_{W'}\cap\ker\widetilde\pi`$. This gives the cyclic group $`C_p\times C_m`$ of order $`pm`$, with the order-$`m`$ subgroup from $`B_{W'}`$. Its occupied labels on that subgroup are precisely $`I_m`$, since $`\epsilon<1`$. The extra hypothesis for $`m=2`$ holds by the original row $`H`$, since $`K`$ has index $`|W'|`$ in this fiber group. The second case of (2) gives a contradiction. This proves the claim and then (1).
