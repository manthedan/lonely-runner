# A path bound with a positive divisor loss

[Main results and proof index](README.md)

## 1. Hypotheses

Use $`13/5<b<3`$ and

```math
\frac{2b-3}{3b-5}<\kappa<1,\qquad
1-\kappa<d<\frac{b-2}{3b-5}.
```

The application takes $`b=\beta`$. In this proof $`b`$ denotes the pair height exponent and the relation coefficients are indexed by the speeds. Suppose

```math
\tfrac18(\log N)^\kappa\le\log H=o(\log N).
```

Use $`\le N`$ distinct positive speeds bounded by $`N^{C_0}`$ with fixed $`C_0`$. The edges are ordered triples of distinct speeds with one primitive relation

```math
a_x x+a_y y+a_z z=0,\qquad
a_xa_ya_z\ne0,\qquad H/2<\max_i |a_i|\le H
```

per triple. Require the height $`\max(x,y)/\gcd(x,y)`$ and the analogous heights at both other pairs to be at least $`N^{b-o(1)}`$. Write

```math
\begin{aligned}
  G&=\gcd(x,y,z),\qquad u_x=\gcd(y,z)/G,\qquad u_y=\gcd(x,z)/G,\qquad u_z=\gcd(x,y)/G,\\
  X&=x/(G u_yu_z),\quad Y=y/(G u_xu_z),\quad Z=z/(G u_xu_y),\\
  a_i'&=a_i/u_i,\qquad a_x' X+a_y' Y+a_z' Z=0.
\end{aligned}
```

These are integers by the [normalization](../long-paths/paths.md#1-statement), where the $`u_i`$ are pairwise coprime and at most $`H`$.

Let $`K=\exp((\log\log N)^3)`$. Give each edge a nonnegative weight at most $`H^{-1+o(1)}`$. At every pair assume the bound

```math
\sum_{z:\,s\mid a_z'} w(x,y,z)
  \le K^{C_0}/s\qquad (s\ge1) \tag{1}
```

and require the analogous bounds at the other pairs, with uniform losses.

**Claim.** The total weight cannot be at least $`N^2/K^{C_0}`$.

Suppose it is. As in [Long paths](../long-paths/paths.md), call a subfamily large if its weight is still $`\ge N^2H^{-o(1)}`$. All asymptotic assertions below allow passage to subsequences.

## 2. Two counts of divisors

For any fixed $`C>0`$, uniformly for $`1\le n\le N^C`$ and $`1\le L\le H`$,

```math
\#\{s\mid n:s\le L\}\le L^d H^{o(1)}. \tag{2}
```

Indeed the count is at most $`L^d\prod_{p\mid n}(1-p^{-d})^{-1}`$. For primes below $`\log N`$ sum over all integers, and for larger primes use that $`n`$ has $`O_C(\log N)`$ prime factors. The logarithm of the product is $`O_{C,d}((\log N)^{1-d})=o(\log H)`$.

For a divisor known to divide a normalized coefficient $`a_i'`$ we can remove the factor $`L^d`$. To see this put $`P=\exp((\log\log N)^2)`$ and denote by $`n_P`$ the positive part of $`|n|`$ supported on primes $`\le P`$, with their full multiplicities. For fixed $`\eta>0`$ summing (1) over smooth $`s>H^\eta`$ costs per pair at most

```math
\exp(O((\log\log N)^3)) H^{-\eta/\log P}
\prod_{p\le P}(1-p^{-1+1/\log P})^{-1}
  \le \exp(O((\log\log N)^3+\log P)-\eta\log H/\log P).
```

We used $`p^{1/\log P}\le e`$ and the harmonic sum up to $`P`$. Thus after negligible loss we have $`(a_i')_P\le H^{o(1)}`$ for every coefficient, by letting $`\eta`$ decrease slowly.

Call a positive integer admissible if its part on those primes is at most the same $`H^{o(1)}`$ threshold. In particular every divisor of a normalized coefficient is admissible. Uniformly for $`1\le n\le N^C`$,

```math
\#\{s\mid n:s\le H,\ s\text{ admissible}\}
  \le H^{o(1)}. \tag{3}
```

The small-prime part has only $`H^{o(1)}`$ possibilities. The other part has at most $`\log H/\log P`$ prime factors counted with multiplicities. Each comes from at most $`O_C(\log N)`$ options. The number of lists is $`H^{o(1)}`$, proving (3).

## 3. Choosing the factors and charging the three gcds

Apply [the local factor selection](../long-paths/paths.md#2-local-divisors-of-the-coefficients) using (3) in place of the small divisor bound there. Each use counts divisors of a normalized coefficient, including the deletions by $`\gcd(a_x',yz)`$ and its analogues. In particular

```math
\gcd(a_x',yz),\ \gcd(a_y',xz),\ \gcd(a_z',xy)
  \le H^{o(1)}. \tag{4}
```

The gcd of any two normalized coefficients is also $`H^{o(1)}`$, by the normalized relation and primitivity. Each ordered pair vertex $`(x,y)`$, with $`x`$ as anchor, has $`H^{o(1)}`$ copies, each labelled by a factor $`F_{y|x}\mid a_y'`$. An edge specifies one copy at each of its six ordered pair vertices. At the specified copy set $`r_y=a_y'/F_{y|x}`$. The local degree and residual bounds of the cited selection hold after pruning on a large subfamily. Specifically the degree at every occupied copy is at least $`H^{-3\sigma}`$, where $`\sigma=o(1)`$, and at this copy the weight with $`s\mid r_y`$ is below $`H^{-100\sigma}`$ for every $`s>H^\eta`$. Here $`\eta=o(1)`$ and $`\sigma\le\eta^2`$. For the opposite residual $`r_z=a_z'/F_{z|x}`$, divisibility by $`s`$ costs at most $`K^{C_0}/s`$. The diagonal choice of $`\eta,\sigma`$ can make the losses in (3) and $`K^{C_0}`$ at most $`H^{o(\sigma)}`$ for every fixed $`C`$, by using successively larger integer values of $`C`$ in the finite stages.

As in [the choice of anchor](../long-paths/paths.md#3-choice-of-anchor), dyadic restrictions and subsequences give uniform limiting exponents

```math
\begin{aligned}
  |a_i'|&=H^{1-D_i+o(1)},\qquad u_i=H^{U_i+o(1)},\qquad
    F_{j|i}=H^{f_{j|i}+o(1)},\\
  0&\le U_i\le D_i\le1,\qquad 0\le f_{j|i}\le1-D_j.
\end{aligned}
```

Write $`C=U_x+U_y+U_z`$. For a fixed $`x,y`$ the three $`u_i`$ can be chosen in at most

```math
H^{dC+o(1)} \tag{5}
```

ways by (2), since $`u_x\mid y`$ and $`u_y,u_z\mid x`$. Once they are given, $`G=\gcd(x,y)/u_z`$ is known. The factors $`F_{x|y},F_{y|x}`$ have only $`H^{o(1)}`$ possibilities. Thus $`a_x',a_y'`$ can be chosen in at most

```math
H^{2-D_x-D_y-f_{x|y}-f_{y|x}+o(1)}
```

ways given the factors. Now $`a_z'`$ divides the nonzero integer $`a_x x+a_y y`$, so by (3) it has only $`H^{o(1)}`$ choices and it determines $`z`$. Multiplying by $`N^2`$ and the edge weight bound, largeness gives

```math
D_x+D_y+f_{x|y}+f_{y|x}\le1+d C. \tag{6}
```

Both other pairs satisfy the same inequality.

## 4. An inequality for choosing the anchor

Let $`l_x,l_y,l_z`$ be the limits of $`\log_H(X/L),\log_H(Y/L),\log_H(Z/L)`$ with $`L=\max(X,Y,Z)`$, allowing $`-\infty`$. The limits are uniform on the chosen bands since $`X:Y:Z=xu_x:yu_y:zu_z`$. At least two of $`l_i-D_i`$ jointly attain the maximum by the normalized relation.

For a prospective anchor $`x`$ with finite $`l_x`$ put

```math
\begin{aligned}
  A_x&=1-(f_{y|x}+f_{z|x})/2,\qquad B_x=(D_y+D_z)/2,\\
  R_x&=\tfrac12\big((f_{y|x}+l_y-l_x)_+
    +(f_{z|x}+l_z-l_x)_+\big).
\end{aligned}
```

Use $`(-\infty)_+=0`$. We show that at some anchor

```math
b(1-R_x-d C)>2 A_x-B_x. \tag{7}
```

The right side is nonnegative since $`A_x\ge B_x`$. The expression $`R_x`$ will measure the number of possible intermediate speeds for a specified path product.

Choose $`x`$ first with $`l_x=0`$, and abbreviate $`A=A_x`$, $`B=B_x`$. From (6), averaging at $`x,y`$ and $`x,z`$ gives

```math
D_x+B\le A+d C,\qquad (1-d)C\le A+B
```

since $`C\le D_x+2B`$. If $`C=0`$, then $`R_x\le1-A`$ gives (7) whenever $`A>0`$. If $`A=0`$, then every $`D_i=0`$ and $`f_{x|y}=f_{x|z}=0`$ by (6). Another index has $`l_i=0`$, and there $`A_i\ge1/2`$, as needed.

Now suppose $`C>0`$ and (7) fails at $`x`$. Put $`\gamma=b-2`$ and

```math
q=d C-(\gamma A+B)/b.
```

Since $`R_x\le1-A`$, failure means

```math
0\le\min(f_{y|x},-l_y)+\min(f_{z|x},-l_z)\le2q. \tag{8}
```

Writing $`B=bd C-\gamma A-bq`$ in the preceding bounds gives

```math
\begin{aligned}
  A&\ge\frac{[1-(1+b)d]C+bq}{1-\gamma},\\
  D_x-A&\ge(1-2bd)C+(2\gamma-1)A+2bq\\
  &\ge \frac{\gamma-(3b-5)d}{1-\gamma} C
    +\frac{b}{1-\gamma}q
    >\frac{b}{1-\gamma}q.
\end{aligned}\tag{9}
```

Here $`2\gamma-1>0`$. Relabel $`y,z`$ to have $`f_{y|x}\ge1-A`$. As $`D_x\le1`$, (9) implies $`f_{y|x}>2q`$. By (8), $`l_y\ge-2q`$.

At anchor $`y`$ we have $`R_y\le1-A_y+2q`$. Also (6) at $`x,y`$ implies

```math
D_y\le A+d C-D_x,\qquad
2 B_y=D_x+D_z\ge C-D_y\ge(1-d)C+D_x-A.
```

Thus the left side of (7) minus its right side at $`y`$ is at least

```math
\begin{aligned}
  \gamma A_y+B_y-bd C-2bq
  &\ge(b-1)B_y-bd C-2bq\\
  &>\left(\tfrac12(b-1)(1-d)-bd\right)C
    +b\left(\frac{b-1}{2(3-b)}-2\right)q>0.
\end{aligned}
```

The coefficients are positive since $`b>13/5`$ and
$`d<(b-2)/(3b-5)<(b-1)/(3b-1)`$ for $`b<3`$. This proves (7).

## 5. The longer paths

Rename positions so that $`x`$ is the anchor in (7), and choose a fixed $`\lambda>0`$ satisfying

```math
\lambda(1-R_x-d C)>1,\qquad
\lambda(2 A_x-B_x)<b. \tag{10}
```

Take an even $`m=(\lambda+o(1))\log N/\log H`$. Apply [the path count](../long-paths/paths.md#4-long-paths) from any occupied starting copy on the $`y`$ side. We detail the checks needed for the length and both new costs.

Alternate the sides and require that each new residual has gcd $`\le H^\eta`$ with the product of preceding residuals in absolute value. All products are at most $`H^{2m}\le N^{2\lambda+1}`$. Any divisor witnessing a violation must be admissible. Thus (3) and the local bounds in §3 exclude total degree at most

```math
H^{o(\sigma)}(H^{-100\sigma}+K^{C_0}H^{-\eta})=o(H^{-3\sigma})
```

at any step. The sum of products of weights along the allowed paths from a given start is at least $`(H^{-3\sigma}/2)^m=N^{-o(1)}`$.

For a moving speed $`v`$ put $`g_v=\gcd(x,v)`$, $`M_v=x/g_v`$, $`n_v=v/g_v`$. On an edge

```math
M_y=Xu_y,\quad M_z=Xu_z,\quad n_y=Yu_x,\quad n_z=Zu_x.
```

As $`l_x`$ is finite, $`Y,Z\le X H^{O(1)}`$ and $`M_y,M_z\ge N^{b-o(1)}`$ by the pair height lower bound. The cumulative gcd of the $`M_v`$ decreases by at most a factor $`u_y`$ on a step from $`y`$ to $`z`$ and $`u_z`$ on the reverse type of step. Write $`S,T`$ for the products of departing and arriving residuals respectively. Multiplying

```math
r_y F_{y|x} n_y\equiv-r_z F_{z|x}n_z\pmod X
```

along the path cancels the interior $`n_v`$ modulo the cumulative gcd. Each interior selected factor is fixed at the traversed copy and can cost at most $`H^{o(1)}`$ in the modulus by (4). As in [the path congruence](../long-paths/paths.md#the-congruence-along-a-path), this gives

```math
\begin{aligned}
  S F_{v_0|x} n_{v_0}&\equiv T F_{v_m|x} n_{v_m}\pmod{M'},\\
  M'&\mid x,\qquad
    M'\ge N^{b-o(1)}H^{-m((U_y+U_z)/2+o(1))}.
\end{aligned}
```

Fixing the ending copy and $`M'`$ costs $`N^{1+o(1)}`$ possibilities, using $`\tau(x)=N^{o(1)}`$. Two such paths have $`S_1T_2-S_2T_1`$ divisible by at least $`M'H^{-o(1)}`$, since the starting numerator is coprime to $`M'`$ and (4) applies to the starting factor. Alternating the sides gives

```math
|S|,|T|\le H^{m(A_x-B_x+o(1))}.
```

In particular the exponent paid for the determinant and modulus loss together is bounded by

```math
\lambda(2 A_x-2 B_x+(U_y+U_z)/2)+o(1)
  \le\lambda(2 A_x-B_x)+o(1)<b.
```

The determinant vanishes, fixing the reduced ratio $`S/T`$.

We have $`\gcd(S,T)\le N^{o(1)}`$ by the step restrictions and the within-edge gcd bound after (4). This gives $`N^{o(1)}`$ choices for the signed products. Their factor lists cost another $`N^{o(1)}`$, since every one of the $`2m`$ residuals is an admissible divisor of the relevant product, so (3) applies.

Given a current copy at $`x,y`$ and both residuals for the step, choose the $`u_i`$ at cost (5). Now $`G,X,Y`$ and $`a_y'`$ are known. The congruence

```math
r_z(F_{z|x} Z)\equiv-a_y'Y\pmod X
```

has at most $`H^{o(1)}`$ residue classes for the parenthesized positive integer by (4). Since $`Z/X\le H^{l_z-l_x+o(1)}`$ when $`l_z`$ is finite, this costs at most

```math
H^{(f_{z|x}+l_z-l_x)_++o(1)}
```

choices. The same estimate holds when $`l_z=-\infty`$, using $`Z/X\le H^{-2}`$ eventually. By (3) there are $`H^{o(1)}`$ choices for the admissible divisor $`F_{z|x}`$ of this product. This recovers $`Z,z`$ and the copy. The other direction interchanges $`y,z`$. Together the intermediate choices cost at most $`H^{m(d C+R_x+o(1))}`$.

Finally multiply by the bound $`H^{-m+o(m)}`$ for the product of edge weights. From the starting copy the total weight is bounded by

```math
N^{1+o(1)} H^{-m(1-R_x-d C+o(1))}
  =N^{1-\lambda(1-R_x-d C)+o(1)}.
```

By (10) this contradicts the lower bound, proving the claim.
