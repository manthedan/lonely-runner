# Paths with two choices of anchor

[Main results and proof index](README.md)

Take the central triples of [The raw surplus](central.md). We prove that there is very little weight where the triple height $`D`$ is large compared with its shortest relation height $`h`$. This is the first upper bound on the relevant range. The strict gain in the exponent comes [afterwards](divisors.md).

**Proposition.** For every fixed $`\xi>0`$ the total weight on central triples with

```math
D>N^{2+\xi}h
```

is at most $`N^{2-\eta}`$ for some $`\eta>0`$ and all sufficiently large $`N`$. The power saving may depend on $`\xi,\kappa`$ and the fixed polynomial height exponent.

## 1. Divisibility at a pair

Suppose otherwise, so that along a subsequence there is $`N^{2-o(1)}`$ such weight. Pass to one of the six orderings and rename labels so that $`x\ge y\ge z`$. Write

```math
ax+by+cz=0,\quad G=\gcd(x,y,z),\quad D=x/G,\quad
h=\max(|a|,|b|,|c|).
```

Keep one relation on each triple as in the proposition of [The raw surplus](central.md). Thus $`h\ge N^{\kappa/2-o(1)}`$, all coefficients are nonzero, $`x/y=N^{o(1)}`$, and all three pair gcds divided by $`G`$ are $`N^{o(1)}`$.

For any two fixed labels, say $`x,y`$, the total weight with $`d\mid c`$ is at most $`N^{o(1)}/d`$, uniformly in $`d`$. Indeed put $`u=\gcd(x,y)/G`$. Then $`u\mid c`$ and $`d/(d,u)`$ must divide $`|c|/u`$. Apply [the pair bound (1)](central.md) with all multiples of $`d/(d,u)`$, allowing the extra factor $`K`$. Now sum over $`u`$, which has at most $`\tau(x)=N^{o(1)}`$ choices, each $`N^{o(1)}`$. This proof applies to each pair. Divide the weights throughout by one common factor $`N^{o(1)}`$ so the bounds are $`1/d`$. We still have total weight $`N^{2-o(1)}`$ and individual weights at most $`1/h`$.

Let $`\rho\to0`$ sufficiently slowly, as detailed in §2. Delete triples on which any of

```math
(a,yz),\quad (b,xz),\quad (c,xy)
```

exceeds $`N^\rho`$, parentheses denoting gcd. This costs at most $`N^{2-\rho+o(1)}`$ by the preceding estimate summed on the divisors of each pair product. Now $`(b,c)\le N^\rho`$ since $`(b,c)\mid x`$ by primitivity. Likewise for $`(a,c)`$ and $`(a,b)`$.

## 2. Two graphs and the choice of divisors

Form two bipartite graphs on the same edge set, one edge per triple. In each graph a component label consists of an anchor speed and $`G`$. Use the following modulus $`m`$, vertex coordinates $`t_l,t_r`$ and associated coefficients $`f_l,f_r`$. The two vertex sets are separate, even if some coordinates agree.

```math
\begin{array}{c|c|cc|cc}
  \text{component label}&m&t_l&t_r&f_l&f_r\\ \hline
  x,G&x/G&y/G&z/G&b&c\\
  y,G&y/G&x/G&z/G&a&c
\end{array}
```

Each vertex in its component is specified by its side and coordinate. The equation becomes

```math
f_l t_l+f_r t_r\equiv0\pmod m.
```

For either side $`i`$ one has $`t_i\le m N^{o(1)}`$, $`(t_i,m)=N^{o(1)}`$ and $`(f_i,m)\le N^\rho`$, by the preceding bounds. There are at most $`N^{2+o(1)}`$ vertices in either graph since $`G`$ divides the anchor. At a vertex the weight of edges for which a given $`d`$ divides the **opposite** coefficient is at most $`1/d`$. In particular the weight there is at most one.

At each vertex we will split off a frequent divisor of its **own** coefficient. Use

```math
k_0=\lceil100/\rho\rceil,\qquad
0<\sigma_1<\cdots<\sigma_{k_0+1}=\rho^2,\qquad
\sigma_{j+1}=100\sigma_j.
```

Choose $`\rho\to0`$ so slowly that the initial loss in weight from $`N^2`$, all preceding subpower factors, the divisor bounds at polynomial height, logarithms and $`k_0`$ are $`N^{o(\sigma_1)}`$. This is possible by keeping $`\rho`$ fixed on sufficiently long successive ranges, handling every fixed polynomial exponent in turn. In particular the deletion in §1 is negligible.

At each vertex in either graph call a divisor frequent at index $`j`$ if its multiples among the own coefficients have original incident weight at least $`N^{-\sigma_j}`$, computed after §1 and before any further restrictions. At most $`N^{\sigma_j+o(\sigma_1)}`$ divisors are frequent at that vertex, since the sum of these weights over all divisors is at most the maximum divisor count of a coefficient. Discard edges at any vertex of original incident weight below $`N^{-\sigma_1}`$. This costs at most $`N^{2-\sigma_1+o(\sigma_1)}`$.

At each of the four ends of a remaining edge take the largest divisor of its own coefficient frequent at index $`j`$. There is always the divisor one. These four choices, as functions of $`j`$, are nondecreasing in size and bounded by $`L N`$. Hence each edge admits a step from $`j`$ to $`j+1`$ at which none of the four sizes grows by a factor exceeding $`N^\rho`$. In fact each end can violate this condition at most $`(1+o(1))/\rho`$ times. Keep a common such $`j`$ on at least $`1/k_0`$ of the weight and write $`\sigma=\sigma_j`$.

Make one vertex copy for each selected divisor at index $`j`$, assigning each incident edge only to its own selected copy. Write $`F_i`$ for the selected divisor on a side and $`s_i=f_i/F_i`$ for the residual coefficient. At a vertex copy and for **every** $`d>N^\rho`$ the incident weight with $`d\mid s_i`$ on its own side is less than $`N^{-100\sigma}`$. Otherwise $`dF_i`$ would have been available at index $`j+1`$ for those edges, contrary to the growth restriction. The weight with $`d`$ dividing the opposite residual coefficient is at most $`1/d`$.

Restrict to common dyadic ranges of $`h,D`$ and of the four selected divisors. This leaves at least $`N^{2-o(\sigma_1)}`$ weight. Iteratively prune all edges at any copy in either graph whose current incident weight is below $`N^{-3\sigma}`$, ignoring isolated copies. Each copy is pruned at most once, so the total loss is at most $`N^{2-2\sigma+o(\sigma_1)}`$. Thus weight $`N^{2-o(1)}`$ survives, with each incident copy in either graph carrying at least $`N^{-3\sigma}`$.

## 3. Counting paths

Pass to a subsequence on which all dyadic parameters have limiting logarithms to base $`N`$. Write $`\alpha`$ for the limiting exponent of $`h`$ and $`\mu`$ for that of $`D`$, hence of $`m`$ in either graph. Then

```math
\kappa/2\le\alpha\le1,\qquad \mu\ge2+\xi+\alpha. \tag{1}
```

In one graph let $`d_i`$ be the limiting exponent of $`F_i`$ and put

```math
p_i=\alpha-d_i,\qquad U_i=F_i t_i.
```

Thus $`0\le p_i\le\alpha`$, $`0<|s_i|\le N^{p_i+o(1)}`$, $`(U_i,m)\le N^{\rho+o(1)}`$ and

```math
s_l U_l+s_r U_r\equiv0\pmod m.
```

Interchange the sides if necessary so $`q=p_l\le p=p_r`$. Write $`s=p+q`$.

Fix a surviving left copy. Count paths of any fixed length $`k`$ starting there. At each step exclude choices where either residual coefficient has gcd exceeding $`N^\rho`$ with the product of all earlier absolute residual coefficients. This excludes weight at most

```math
N^{-100\sigma+o(\sigma_1)}+N^{-\rho+o(\sigma_1)}
```

by summing the two divisibility estimates of §2 on the divisors of a fixed-length product. At least half the lower bound $`N^{-3\sigma}`$ remains. Since each edge costs at most $`1/h`$, this gives at least $`N^{k\alpha-o(1)}`$ paths. Repeated vertices are allowed.

Let $`P,Q`$ be the products of the residual coefficients at departing and arriving ends respectively along such a path. Then

```math
P U_{\mathrm{start}}\equiv(-1)^k Q U_{\mathrm{end}}\pmod m,\qquad
(P,Q)=N^{o(1)}.
```

The gcd bound follows from the within-edge bound of §1 and the cross-step exclusions. We have bounds $`|P|\le P_0`$, $`|Q|\le Q_0`$ with $`P_0 Q_0=N^{ks+o(1)}`$ by multiplying the alternating bounds on the two sides.

For each terminal copy there are at most

```math
N^{o(1)}(1+P_0 Q_0/m)
```

possible pairs $`P,Q`$. Indeed the cross determinant of any two pairs is divisible by $`m/(m,U_{\mathrm{start}})`$. Divide into dyadic ranges $`|Q|\asymp Q_*`$. Distinct slopes $`P/Q`$ are separated by at least $`m N^{-o(1)}/O(Q_*^2)`$ in an interval of length $`O(P_0/Q_*)`$. For each slope the gcd bound permits only $`N^{o(1)}`$ pairs. Factoring the products into the ordered residual coefficients also costs only $`N^{o(1)}`$ since $`k`$ is fixed.

Recover interior copies successively starting from the fixed initial copy. At a new vertex on side $`i`$, guess its divisor $`F_i`$ in at most $`N^{d_i+o(1)}`$ ways. The congruence then specifies $`t_i`$ up to at most $`N^\rho`$ classes modulo $`m`$, since $`(f_i,m)\le N^\rho`$. There are at most $`N^{o(1)}`$ possible coordinates per class. A path is specified by its copies, since the component fixes the anchor and each triple has just one edge. There are at most $`N^{1+o(1)}`$ terminal copies in the component, using the frequent-divisor count.

Comparing with $`N^{k\alpha-o(1)}`$ and subtracting the interior exponents $`d_i=\alpha-p_i`$ gives

```math
\begin{array}{lll}
  k=2r+1: & \alpha+r s\le 1+((2r+1)s-\mu)_+, & r\ge0,\\
  k=2r: & \alpha-q+r s\le 1+(2r s-\mu)_+, & r\ge1.
\end{array} \tag{2}
```

Indeed an odd length has $`r`$ interior vertices on each side and an even length has $`r`$ right and $`r-1`$ left interior vertices.

## 4. First crossing

If $`s>0`$, take the first length in (2) at which the left side exceeds one. Such a length exists and is at least two. If it is $`2r`$ then $`\alpha+(r-1)s\le1`$, hence

```math
\mu\le1+r s-\alpha+q\le2-2\alpha+s+q.
```

If it is $`2r+1`$ then $`\alpha-q+r s\le1`$ and

```math
\mu\le1+(r+1)s-\alpha\le2-2\alpha+s+q.
```

In either case $`\mu\le2+\alpha`$, contradicting (1). Thus $`s=0`$ in **both** graphs.

For fixed $`x,y`$ there are $`N^{o(1)}`$ choices for $`G`$. At the first graph's vertex labeled by $`y`$ there are only $`N^{o(1)}`$ copies and, since $`s=0`$, only $`N^{o(1)}`$ possible residual coefficients. Hence $`b`$ has $`N^{o(1)}`$ choices. The second graph's vertex labeled by $`x`$ gives the same conclusion for $`a`$. Now $`z`$ divides the nonzero integer $`ax+by`$ of polynomial magnitude. This gives only $`N^{o(1)}`$ choices of $`z`$. Thus at most $`N^{2+o(1)}`$ surviving triples, each of weight at most $`N^{-\kappa/2+o(1)}`$, carry total weight $`N^{2-o(1)}`$. The contradiction proves the proposition.
