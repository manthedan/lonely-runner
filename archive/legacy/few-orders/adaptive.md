# An adaptive factorization

[Main results and proof index](README.md)

## 1. The aim

Let $`N`$ tend to infinity, $`H=N^{o(1)}`$ tend to infinity and put

```math
h=\log H,\qquad W=\exp(\sqrt h).
```

Take two lists of at most $`N`$ distinct positive integers each. Assign an edge to some ordered pairs $`(v,w)`$, one vertex from each side. For an integer $`g\ge1`$ all labels have additive order greater than $`N`$ modulo $`g`$, and every edge carries a shortest solution on its line

```math
av\equiv bw\bmod g,\qquad
a b\ne0,\qquad H\le\max(|a|,|b|)<2H. \tag{1}
```

Shortest here requires only that no nonzero solution in the same rational direction have a smaller maximum absolute coefficient.

Suppose there are at least $`N^2\exp(-h^{1/3})`$ edges. Then on a subgraph with at least

```math
N^2 W^{-O(1)} M^{-C_0/\log h} \tag{2}
```

edges we obtain

```math
(a,b)=\pm\left(\frac{A_w Q_v}{d},
  \frac{A_v Q_w}{d}\right) \tag{3}
```

with the following data.

* At each vertex $`z`$ there is one nonzero signed integer $`A_z`$ and one positive integer $`Q_z`$.
* At each edge $`d`$ is a positive integer dividing both $`Q_v,Q_w`$.
* For dyadic lower endpoints $`I,J,B,C,D`$ common to the subgraph, $`|A_v|\in[I,2I)`$, $`|A_w|\in[J,2J)`$, $`Q_v\in[B,2B)`$, $`Q_w\in[C,2C)`$ and $`d\in[D,2D)`$. All endpoints are at most $`H^{O(1)}`$, and $`M=IJ`$ in (2). In particular $`JB,IC\le4HD`$.

Here $`C_0`$ is an absolute constant independent of the parameter $`\kappa`$ in [the kernel estimates](powers.md).

## 2. First factorization with an edge-dependent gcd

From a bipartite graph of $`\rho N^2`$ edges choose a first vertex $`x`$ such that the graph on its second-side neighbors and all their first-side neighbors contains at least $`\rho^2 N^2`$ edges. This follows by averaging over $`x`$, since the sum of squares of the second-side degrees is at least $`\rho^2 N^3`$. Keep this graph.

Write $`r_z=(z\bmod g)/g`$ using representatives in $`[0,1)`$. All remaining second vertices are one step from $`x`$ and first vertices are at most two steps away. Using one fixed path per vertex write

```math
r_z=\frac{p_z r_x+t_z}{q_z},\qquad
p_z,t_z,q_z\in\mathbb Z,\quad p_z\ne0,\quad q_z>0,\quad
\gcd(p_z,t_z,q_z)=1.
```

These integers are bounded in absolute value by $`H^{O(1)}`$ by successive use of $`a r_v-b r_w\in\mathbb Z`$, with integer correction at most $`4H`$ in absolute value. The reduced denominator of $`r_x`$ exceeds $`N`$. Consequently on every edge

```math
\frac{a p_v}{q_v}=\frac{b p_w}{q_w},\qquad
  \frac{a t_v}{q_v}-\frac{b t_w}{q_w}\in\mathbb Z.
```

Indeed otherwise clearing denominators would express $`r_x`$ as a rational number of height $`H^{O(1)}`$.

Set $`k=\gcd(q_v,q_w)`$. The two relations show that $`q_v/k`$ divides both $`a p_v`$ and $`a t_v`$, hence divides $`a`$. Likewise $`q_w/k`$ divides $`b`$. Thus writing $`b_v=p_v/\gcd(p_v,p_w)`$ and $`b_w=p_w/\gcd(p_v,p_w)`$, the coefficient pair equals

```math
\pm c(b_w q_v/k,b_v q_w/k)
```

for a positive integer $`c`$. The least such $`c`$ giving a solution is the denominator of $`(b_w t_v-b_v t_w)/k`$ and divides $`k`$. By shortestness this is the actual value. Set $`d=k/c`$, so

```math
(a,b)=\pm (b_w q_v/d,b_v q_w/d),\qquad
b_v=\frac{p_v}{\gcd(p_v,p_w)},\quad
b_w=\frac{p_w}{\gcd(p_v,p_w)}. \tag{4}
```

In (4) the $`p_z,q_z`$ are fixed at vertices, while $`b_v,b_w,d`$ can depend on the edge. In particular $`|b_v|,|b_w|\le2H`$, since $`d\mid q_v,q_w`$.

## 3. Changing the reference vertex

We will update (4), preserving all its conditions without needing the initial representations of $`r_z`$. First restrict to dyadic bands for $`|b_v|,|b_w|`$ with lower endpoints $`I,J`$ retaining the most edges. Put $`M=IJ`$. Whenever $`\log M\le \sqrt h`$, stop. At each vertex choose one of the occurring $`b_z`$ values independently and uniformly. There are at most $`4I,4J`$ choices on the two sides. Some choice retains at least a $`1/(16M)`$ proportion of edges with both chosen values. This costs a factor at most $`W^{O(1)}`$ and gives $`A_z=b_z`$ fixed at each vertex, as required in (3), with $`Q_z=q_z`$.

If $`\log M> \sqrt h`$, make another choice of a first vertex $`x`$ as in Section 2, keeping the indicated subgraph. Its vertices have reduced fractions

```math
p_z/p_x=u_z/l_z,\qquad l_z>0,
  \qquad |u_z|,l_z\le(2M)^2.
```

Indeed on an edge the ratio of the two $`p`$ values is the ratio of the $`b`$ values, so both reduced parts are at most $`2M`$. Paths of length at most two suffice.

We may replace

```math
p_z\ \text{by }u_z,\qquad q_z\ \text{by }l_z q_z,\qquad
d\ \text{by }d\,\gcd(l_v,l_w).
```

Both divisibilities by the new $`d`$ still hold. The resulting (4) is valid up to the allowed sign. Indeed the old $`b_v,b_w`$ equal, up to simultaneous sign,

```math
\frac{u_v l_w}{\gcd(u_v,u_w)\gcd(l_v,l_w)},\qquad
  \frac{u_w l_v}{\gcd(u_v,u_w)\gcd(l_v,l_w)}
```

by reduction of the ratio. Thus the new values are $`u_z/\gcd(u_v,u_w)`$ and (4) is preserved after changing $`q_z,d`$.

Choose new dyadic bands as above, with product of lower endpoints $`M'`$. If

```math
\log M'\ge \frac{\log M}{256},
```

stop and choose one value at each vertex as in the first stopping rule. Now each new $`b_z`$ divides its fixed $`u_z`$. By the [divisor bound](../high-order/harmonics.md#5-allowing-larger-multiplicities), their number at that vertex is at most

```math
\exp(O((\log M)/\log\log M))
  \le \exp(O((\log M')/\log h)),
```

since $`\log M>\sqrt h`$. Use the new $`M'`$ as the final $`M`$ for (2). If the comparison fails continue with $`M'`$ in place of $`M`$.

## 4. Cost of the restrictions

The successive nonterminal values of $`\log M`$ decrease by factors of at least $`256`$ from at most $`2\log(2H)`$ until the first stopping rule applies. Thus there are at most $`(\log h)/\log 256+O(1)`$ updates, and the sum of $`\log(2M)`$ over updates is $`O(h)`$. As each update multiplies $`q_z`$ by at most $`(2M)^2`$, all $`q_z`$ and hence $`d`$ are bounded by $`H^{O(1)}`$.

Write $`\rho`$ for the current edge count divided by $`N^2`$. Each choice of a reference vertex and dyadic bands costs at most the change

```math
-\log \rho\longmapsto -2\log \rho+O(\log h).
```

Indeed each of the two dyadic subdivisions has $`O(h)`$ choices. Starting at $`-\log\rho\le h^{1/3}`$, after the indicated number of steps the cost is at most $`O(h^{1/3+1/8})=O(\sqrt h)`$ in the logarithm. The final choices of the $`A_z`$ thus give at least (2) edges. Restricting the remaining three parameters $`Q_v,Q_w,d`$ to dyadic bands costs only a further $`O(\log h)`$ in the logarithm. This proves (2) and (3).
