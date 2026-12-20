# Popular sums and a common set of small doubling

[Theorem 2](README.md#2-results)

Here $`r\ge2`$. We use elementary forms of the arguments of Balog and Szemerédi, Gowers and Petridis. All sets in this chapter are finite sets of integers.

## 1. Popular total sums

Write $`A_i=\{a_i v:v\in V_i\}`$. For $`s\in\mathbb Z`$ let $`m(s)`$ count the representations $`s=x_1+\cdots+x_r`$ with $`x_i\in A_i`$. On expanding (5) and using the absolute coefficient bounds, we get

```math
\sum_s m(s)^2\gtrsim N^{2r-1},\qquad
m(s)\le N^{r-1},\quad\sum_s m(s)\le N^r.
```

Therefore there is a set $`A`$ of $`\asymp_*N`$ popular sums, each with $`m(s)\gtrsim N^{r-1}`$. Indeed cut at half the left side of the first bound divided by $`N^r`$, keeping at least half the squared sum.

Thus $`\gtrsim N^r`$ tuples have sum in $`A`$. Fix the last $`r-2`$ entries so that $`\gtrsim N^2`$ pairs from $`A_1,A_2`$ sum into one translate $`A'`$ of $`A`$. Let $`f_B(t)=\sum_{x\in B}e(xt)`$. By Hölder,

```math
N^2\lesssim \int f_{A_1} f_{A_2}\overline{f_{A'}}
  \le \|f_{A_1}\|_2\,\|f_{A_2}\|_4\,\|f_A\|_4
  \le N^{5/4}\|f_A\|_4.
```

Here the fourth power of the $`L^4`$ norm is the additive energy and is bounded by the cube of the cardinality. Thus $`E(A)\gtrsim N^3`$.

## 2. A subset with few differences

Using $`E(A)=\sum_d |A\cap(A+d)|^2`$, keep the differences $`d`$ with $`|A\cap(A+d)|\gtrsim N`$ by the same threshold argument. They form a set $`D`$ with $`|D|\lesssim N`$. In the bipartite graph on two copies of $`A`$ with an edge when the difference belongs to $`D`$, the density $`\delta`$ satisfies $`\delta\gtrsim1`$.

Put $`n=|A|`$, $`\beta=\delta^3/256`$. Call an ordered pair of left vertices bad if they have fewer than $`\beta n`$ common neighbors. The neighborhood $`L`$ of a uniformly chosen right vertex has expected size $`\delta n`$ and contains fewer than or equal to $`\beta n^2`$ bad pairs in expectation. Its size is at least $`\delta n/2`$ with probability at least $`\delta/2`$. We can therefore take $`L`$ this large with at most $`4\beta n^2/\delta\le |L|^2/16`$ bad pairs.

Remove from $`L`$ the vertices having more than $`|L|/4`$ bad partners in $`L`$. The resulting $`T`$ has size $`\gtrsim N`$. For any $`u,v\in T`$ there are at least $`|L|/2`$ choices of $`z\in L`$ good with both. Consequently there are $`\gtrsim N^3`$ walks of length four from $`u`$ to $`v`$, by going through $`z`$ in the middle with a common neighbor on each side. Vertices may repeat. With $`u`$ fixed each walk is determined by its four signed differences in $`D=-D`$. Thus each $`u-v`$ has $`\gtrsim N^3`$ representations as a sum of four members of $`D`$. Since $`|D|^4\lesssim N^4`$, this proves $`|T-T|\lesssim N`$.

Every $`s\in T\subset A`$ still has $`\gtrsim N^{r-1}`$ representations. For each $`i`$ fix the entries in all other positions so that $`\gtrsim N`$ choices in $`A_i`$ give a sum in $`T`$. This gives the translated subsets required in (6).

## 3. Bounded repeated sums and the converse

Write $`\Sigma_k T`$ for the sum of $`k`$ copies of $`T`$. Under (6) with $`|T|\gtrsim N`$ one has $`|\Sigma_k T|\lesssim N`$ for every fixed $`k\ge1`$. Here is the short argument. Take a nonempty $`U\subset T`$ minimizing $`L=|U-T|/|U|`$, so $`L\lesssim1`$. For every finite set $`C`$ we have

```math
|U+C-T|\le L|U+C|.
```

Order the elements $`c`$ of $`C`$. At each step let $`U_c`$ consist of the elements $`u\in U`$ for which $`u+c`$ is new in $`U+C`$. The contribution of that step in $`U+C-T`$ is at most

```math
|U-T|-|(U\setminus U_c)-T|
  \le L|U|-L|U\setminus U_c|=L|U_c|,
```

since each point from the second term already occurred after translating by $`c`$. Summing gives the claim. Iterating with negative repeated sums for $`C`$ yields $`|\Sigma_k T|\le |U-\Sigma_k T|\le L^k|U|\lesssim N`$.

Now take coefficients one. Restrict each $`x_i`$ to $`a_i B_i`$ in (6). These $`\gtrsim N^r`$ tuples have their totals in a translate of $`\Sigma_r T`$. By Cauchy–Schwarz they yield $`\gtrsim N^{2r-1}`$ ordered pairs with the same total. Thus (5) follows by expansion. This proves the remaining assertions of Theorem 2.
