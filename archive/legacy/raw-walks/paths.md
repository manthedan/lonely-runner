# Odd paths and canceled factors

[Main results and proof index](README.md)

Keep the [prepared graph](prepare.md) with the assignments of [Theorem 1](README.md#2-the-path-theorem), writing

```math
S=[BC]=2h-t-u.
```

## 1. A random path

Take an odd number of steps $`n=2k+1`$, with fixed $`k\ge1`$. Start with a uniform edge, traversed from left to right. At each further step choose a uniformly random incident edge given the current vertex, independently of the past. Every step has the uniform edge marginal. The reverse path has the analogous law starting from the right, since a path has probability equal to the reciprocal of the edge count times the reciprocals of the interior degrees. In particular the probability of each path has exponent

```math
-2-h-k(w_L+w_R). \tag{12}
```

All vertices use the same anchor $`x`$.

Denote the original endpoint labels by $`y_0,z_n`$. Write $`b_0,c_0`$ for their assigned factors at vertex zero in (3), $`b_n,c_n`$ for those at the last vertex, and $`B_j,C_j`$ for the unassigned factors of edge $`j`$. Put

```math
\begin{aligned}
  P&=b_0 b_n\prod_{j\ {\mathrm{odd}}} B_j\prod_{j\ {\mathrm{even}}} C_j,\\
  Q&=c_0 c_n\prod_{j\ {\mathrm{odd}}} C_j\prod_{j\ {\mathrm{even}}} B_j,
  & [P]=[Q]=h+k S.
\end{aligned}
```

The exponents use (6) and the fact that each side contributes all its assigned factors once.

Multiplying the edge congruences $`|b|y\equiv \sigma |c|z\bmod x`$ with fixed $`\sigma=-\operatorname{sgn}(bc)`$, using the reversed equation on even steps, gives

```math
P y_0\equiv\sigma Q z_n\pmod{x/d}
  \quad(d\mid x,\ d\le N^{o(1)}). \tag{13}
```

Each interior vertex contributes its label and both its factors to both sides. These cancel up to a subpower loss of modulus by (1) and (7).

## 2. The common factor

Use (4) on each edge. At each interior vertex the specified $`F,G`$ there each occur once in $`P`$ and once in $`Q`$. Divide out their product over the interior vertices, denoted by $`M`$. Its exponent is $`k(S-s)`$, using $`k`$ vertices of each kind and fixed limiting exponents.

We have with probability tending to one

```math
\gcd(P/M,Q/M)\le N^{o(1)}. \tag{14}
```

To see this, consider the remaining factors.

* The initial and terminal factors on the $`P`$ side divide a $`b`$, and on the $`Q`$ side divide a $`c`$, including the specified factors at those endpoints. Thus they give subpower cross gcds by the prime coloring (8).
* The within-edge gcds are controlled by (6). For each later edge the two residuals $`B_*,C_*`$ have subpower gcds with all factors on the earlier edges, in probability. To prove this last assertion, test whether a residual has any divisor greater than $`N^\rho`$, $`\rho>0`$ fixed, in a subpower list determined by the preceding history. Use as list all divisors of the product of earlier factors.

If such a test succeeded with probability bounded below along a subsequence, at each departing vertex take a history there maximizing the probability of success on the next edge. This choice works because the next edge is independent of the history given the vertex. As the marginal edge is uniform, a full restriction has a specified divisor of the residual at this vertex of exponent at least $`\rho`$. This contradicts maximality in (4).

The reversed path gives the required cross gcds against the final factors as well. Sending the cutoffs to zero slowly and using the fixed length gives (14).

## 3. Reversing the path

Retain paths satisfying (14) and the key bounds (11) at all vertices. They have probability tending to one. For each such path put

```math
p=P/M,\qquad q=Q/M,\qquad [p]=[q]=\tau=h+k s.
```

Equation (13) holds for $`p,q`$ with possibly another subpower loss of modulus, by (7).

Given the tuple

```math
x,y_0,z_n,p,q
```

guess $`M`$ at cost $`N^{k(S-s)+o(1)}`$. Factoring $`P,Q`$ now gives the endpoint factors and all $`B_j,C_j`$ up to subpowers. From the starting vertex we can recover the key of the next vertex up to subpowers by [the neighboring key calculation](prepare.md#3-recovering-a-neighboring-key). To recover the vertex itself use the key multiplicity bound. Iterate through all interior vertices. No such cost occurs at the last vertex since its label and both its factors are known. There is only one edge between any two vertices.

Thus each tuple has at most

```math
N^{k(S-s)+k(w_L-h+t+w_R-h+u)+o(1)}
  =N^{k(w_L+w_R-s)+o(1)}
```

preimages among the retained paths.

Consequently (12) gives at least $`N^{2+\tau-o(1)}`$ distinct tuples. But at fixed endpoint labels and $`x`$ there are at most

```math
N^{(2\tau-\mu)_++o(1)}
```

pairs $`p,q`$. Indeed fix the lost divisor of $`x`$ up to subpowers. The congruence forces the cross determinant to be divisible by $`x`$ up to a subpower loss since $`(x,y_0)`$ is subpower. Thus different ratios $`p/q`$ are separated by at least $`N^{\mu-2\tau-o(1)}`$ in an interval of length $`N^{o(1)}`$. The multiplicity at a ratio is subpower by (14). This proves the bound.

We get $`2+\tau\le3+(2\tau-\mu)_+`$, so $`\tau`$ cannot be in $`(1,\mu-1)`$. This proves (5), since $`k=0`$ uses just $`h\le1`$. If $`0<s<\mu-2`$, the first term above one in the progression $`h+k s`$ would lie in the forbidden interval. This also proves the last assertion of [Theorem 1](README.md#2-the-path-theorem).
