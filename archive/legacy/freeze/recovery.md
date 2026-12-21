# Recovering a normalized coefficient at a pair

[Main results and proof index](README.md)

## 1. Statement

Fix $`c_0,\epsilon,C,\nu>0`$ and let

```math
c_0(\log N)^\epsilon\le T=o(\log N),\qquad
H=\exp(T),\qquad P=\exp((\log T)^2).
```

In each of three positions take at most $`N`$ distinct positive integer labels bounded by $`N^C`$. Each triple $`(x,y,z)`$ of positive weight $`w`$ has a primitive relation

```math
ax+by+cz=0,\qquad abc\ne0,\qquad h=\max(|a|,|b|,|c|)\le H.
```

Assume $`w\le1/h`$. In every participating triple the largest label is at most $`H^4`$ times the smallest, and each pair has height at least $`N^{2+\nu}`$, where the height of $`x,y`$ is $`\max(x,y)/\gcd(x,y)`$.

Use the normalization

```math
\begin{aligned}
  G&=\gcd(x,y,z),\qquad
    u_x=\gcd(y,z)/G,\qquad u_y=\gcd(x,z)/G,\qquad u_z=\gcd(x,y)/G,\\
  X&=x/(G u_y u_z),\qquad Y=y/(G u_x u_z),\qquad Z=z/(G u_x u_y),\\
  a'&=a/u_x,\qquad b'=b/u_y,\qquad c'=c/u_z.
\end{aligned}
```

The $`u_i`$ are pairwise coprime. As $`\gcd(u_x,x/G)=1`$, we have $`u_x\mid a`$ and likewise in the other positions. Thus all the displayed quantities are integral, the $`u_i`$ are at most $`H`$, and

```math
a'X+b'Y+c'Z=0. \tag{1}
```

Assume the opposite divisor bound at each pair

```math
\sum_{z:\,m\mid c'} w(x,y,z)\le H^{o(1)}/m
  \qquad(m\ge1), \tag{2}
```

and likewise for the other pairs. For $`a'`$ assume that the part of $`|a'|`$ supported on primes $`\le P`$ is at most $`H^{o(1)}`$ and $`\gcd(a',yz)\le H^{o(1)}`$. Impose the analogous conditions on $`b',c'`$. All bounds are uniform.

At the ordered pair $`(x,y)`$ call $`b'`$ the own coefficient. For $`d\ne0`$ its load is

```math
L(x,y;d)=\sum_{z:\,b'=d} w(x,y,z).
```

**Recovery lemma.** For any fixed $`\zeta>0`$ there is $`\delta>0`$ such that

```math
\sum_{x,y,z:\ L(x,y;b')< H^{-\zeta}}w(x,y,z)
  \le N^2 H^{-\delta} \tag{3}
```

for all sufficiently large $`N`$. This holds at all six ordered pairs of positions.

In particular each pair can be given a list of $`\exp(o(T))`$ own coefficients, with every triple using a listed value at all six pairs except for aggregate weight $`N^2\exp(-\omega(\log T))`$. Indeed take $`\zeta\downarrow0`$ sufficiently slowly in (3) and list all values of load at least $`H^{-\zeta}`$. Their number is at most $`H^{\zeta+o(1)}`$ by (2) at $`m=1`$.

The proof uses the local factors from [Long paths](../long-paths/paths.md#2-local-divisors-of-the-coefficients). We give the details for this range of $`T`$. We first [freeze the pair gcds](paths.md) so that one large modulus works throughout each component. Once the endpoint limits the choices for the arriving residuals, (2) bounds the sum over all intermediate vertices.

## 2. Divisors and the choice of local factors

Call a positive integer admissible if it is at most $`H`$ and its part on primes $`\le P`$ is at most the common $`H^{o(1)}`$ bound for the normalized coefficients. Uniformly for $`1\le n\le N^{10}`$,

```math
\#\{d\mid n:d\text{ admissible}\}=H^{o(1)}. \tag{4}
```

Indeed there are $`H^{o(1)}`$ choices for the part on small primes. Each remaining factor is a product of at most $`T/(\log T)^2`$ primes with repetition, chosen from $`O(\log N)`$ possibilities. The logarithm of the number of lists is $`o(T)`$ since $`\log\log N=O(\log T)`$. We also have

```math
\gcd(b',c')\le H^{o(1)}, \tag{5}
```

since this gcd divides $`X`$ by (1) and primitivity, and $`X\mid x`$.

If (3) fails, take a subsequence on which the triples in (3) have weight at least $`N^2 H^{-o(1)}`$. In what follows a family is large if it still has this much weight, allowing different vanishing losses. Start with only those triples. Apply [the freezing lemma](paths.md) before any further selection. This leaves a large family.

Use the bipartite graphs at the anchor position $`x`$. An edge is one triple, joining vertices $`(x,y)`$ and $`(x,z)`$. The own coefficients at the ends of this edge are $`b',c'`$, respectively. Degree means the sum of incident weights. We will make copies of each vertex, indexed by positive factors $`F_y\mid b'`$ or $`F_z\mid c'`$, with each edge assigned to just one copy at each end. Put

```math
r_y=b'/F_y,\qquad r_z=c'/F_z.
```

These signed integers are the residuals of the edge. At a copy the factor is fixed and the residual can vary.

Take a slowly decreasing $`\eta\to0`$ and put $`k=\lceil4/\eta\rceil`$. Use thresholds

```math
0<\sigma_1<\cdots<\sigma_{k+1}=\eta^2,\qquad
\sigma_{j+1}=100\sigma_j.
```

By keeping $`\eta`$ fixed for sufficiently long ranges, all the $`H^{o(1)}`$ loss factors so far, including those in the hypotheses, (4), (5), the initial weight lower bound and freezing, can be required to be $`H^{o(\sigma_1)}`$. We require the same for $`k`$ and $`\log N`$, in particular $`\sigma_1 T\to\infty`$.

Measure all degrees and local divisor frequencies on the present family. Ignore edges touching a vertex of degree below $`H^{-\sigma_1}`$ at cost at most $`2N^2 H^{-\sigma_1}`$. For each remaining edge at each end take, at level $`j`$, the largest positive divisor of the own coefficient whose multiples there have weight at least $`H^{-\sigma_j}`$. The choice exists by the degree bound. At a given vertex the number of possible choices at this level is at most $`H^{\sigma_j+o(\sigma_1)}`$, by summing the divisor frequencies using (4) and the degree upper bound from (2).

Each of the two choices on a given edge is nondecreasing with $`j`$ and at most $`H`$. Thus at some $`j\le k`$ neither choice grows by a factor greater than $`H^\eta`$ at the next level. Keep one common such $`j`$ on a subfamily losing at most a factor $`k`$ of weight. Use the factors at that level and put $`\sigma=\sigma_j`$. At any copy and any $`s>H^\eta`$, the weight there with $`s`$ dividing the own residual is below $`H^{-100\sigma}`$. Otherwise the product of $`s`$ and the factor of this copy would qualify at level $`j+1`$ for each such edge, contradicting the growth condition. For the opposite residual at that copy the corresponding weight is at most $`H^{o(\sigma)}/s`$ by (2).

Restrict $`|r_y|`$ and $`|r_z|`$ to common dyadic bands at a loss of at most $`(1+T)^{O(1)}=H^{o(\sigma_1)}`$. Prune edges incident to copies of current degree below $`H^{-3\sigma}`$ until stable, removing at most $`2N^2 H^{-2\sigma+o(\sigma_1)}`$ weight. The family remains large, and the local upper bounds persist.

Passing to a subsequence, write

```math
|r_y|=H^{e_y+o(1)},\qquad |r_z|=H^{e_z+o(1)},\qquad
E=(e_y+e_z)/2
```

uniformly on the remaining edges, where $`0\le e_y,e_z\le1`$. We have $`e_y\ge\zeta`$. Indeed at $`(x,y)`$ there are at most $`H^{\sigma+o(\sigma_1)}`$ copies, and at each copy at most $`H^{e_y+o(1)}`$ values of $`b'=F_y r_y`$. Each has load below $`H^{-\zeta}`$ in the original family by the restriction in (3). Summing over at most $`N^2`$ vertices proves the assertion by largeness. In particular $`E>0`$.

## 3. Paths from a fixed copy

Fix $`0<\xi<\min(1/10,\nu/4)`$, and take an even integer

```math
m=(1+\xi+o(1))\frac{\log N}{ET}.
```

This tends to infinity. Start at any occupied copy on the $`y`$ side and follow paths of length $`m`$, alternating sides. The anchor value $`x`$ is now fixed. At each step require the absolute value of each of the two new residuals to have gcd at most $`H^\eta`$ with the product of the absolute residuals at all earlier steps.

That product is at most $`H^{m(2E+o(1))}=N^{2+2\xi+o(1)}\le N^{10}`$. A gcd violating the requirement is an admissible divisor of it. By (4) and the local bounds of §2 the excluded degree at any step is at most

```math
H^{o(\sigma)}
\big(H^{-100\sigma}+H^{-\eta+o(\sigma)}\big)
  =o(H^{-3\sigma}).
```

Thus the sum of products of edge weights over the allowed paths is at least

```math
(H^{-3\sigma}/2)^m=N^{-o(1)}. \tag{6}
```

For a moving label $`v`$ put

```math
M_v=x/\gcd(x,v),\qquad n_v=v/\gcd(x,v).
```

Let $`M_*`$ be the gcd of the $`M_v`$ in the entire connected component of the starting copy. By [freezing](paths.md), the height lower bound and comparability of the labels,

```math
M_*\ge M_{v_0}N^{-o(1)}
  \ge N^{2+\nu-o(1)}, \tag{7}
```

where $`v_0`$ is the starting label. On any edge we have

```math
M_y=Xu_y,\qquad M_z=Xu_z,\qquad n_y=Yu_x,\qquad n_z=Zu_x.
```

Thus $`M_*\mid X`$ by coprimality of $`u_y,u_z`$. At every step (1) gives

```math
r_y F_y n_y\equiv-r_z F_z n_z\pmod{M_*}. \tag{8}
```

Let $`S`$ be the product of the residuals at the departing ends and $`R`$ the product at the arriving ends. Alternation gives

```math
|S|,|R|\le H^{m(E+o(1))}=N^{1+\xi+o(1)}.
```

Write $`v_0,\ldots,v_m`$ for the successive labels and $`F_0,\ldots,F_m`$ for the factors at the visited copies. Multiply (8) along the path, putting the departing term on the left in each step. The interior $`n_v`$ are units modulo $`M_*`$, so

```math
\left(\prod_{j=1}^{m-1}F_j\right)
(S F_0 n_{v_0}-R F_m n_{v_m})
\equiv 0\pmod{M_*}. \tag{9}
```

The sign uses even $`m`$.

For two paths ending at the same copy, eliminate $`F_m n_{v_m}`$ in (9), carrying both interior products. Since $`\gcd(F_j,M_*)\le H^{o(1)}`$ by $`M_*\mid x`$ and the gcd hypotheses, the determinant $`S_1R_2-S_2R_1`$ is divisible by an integer at least

```math
M_* H^{-o(m)}\ge N^{2+\nu-o(1)}.
```

Here $`n_{v_0}`$ is also a unit. The determinant has absolute value at most $`N^{2+2\xi+o(1)}`$, so it vanishes. Hence the ending copy fixes the reduced ratio $`S/R`$.

## 4. Charging arrivals

We have $`\gcd(S,R)\le N^{o(1)}`$. Indeed the gcd of the two residuals within any step is $`H^{o(1)}`$ by (5). Adding the two residuals to the existing products increases the gcd by a factor of at most this within-step gcd times the gcd of each new residual with the product of both old products. This follows prime by prime, and costs at most $`H^{2\eta+o(1)}`$ per step by the path restrictions. It follows that the signed product $`R`$ has at most $`N^{o(1)}`$ possibilities at a fixed ending copy. Each arriving residual divides $`R`$ and is admissible in absolute value. Thus by (4) the number of ordered lists of signed arriving residuals is also at most

```math
N^{o(1)}(2H^{o(1)})^m=N^{o(1)}.
```

Fix such a list $`\rho_1,\ldots,\rho_m`$. At any current copy, all edges with arriving residual $`\rho_j`$ have opposite coefficient divisible by $`|\rho_j|`$. By (2) their total weight is at most $`H^{o(1)}/|\rho_j|`$, uniformly over the copy and the preceding path. Each edge determines a single next copy. Applying this bound from the last step backwards, the sum of products of weights of paths with this list is at most

```math
\prod_{j=1}^m \frac{H^{o(1)}}{|\rho_j|}
  =\frac{N^{o(1)}}{|R|}
  =N^{-1-\xi+o(1)}.
```

The last equality follows from the uniform lower bounds on the two residual sizes and alternation. The estimate includes all choices of intermediate vertices and can even ignore the endpoint restriction when summing over those vertices.

There are at most $`N H^{\sigma+o(\sigma_1)}=N^{1+o(1)}`$ possible ending copies at this anchor. Summing over them and their lists gives an upper bound $`N^{-\xi+o(1)}`$, contradicting (6). This proves (3).
