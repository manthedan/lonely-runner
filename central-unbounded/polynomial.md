# A polynomial cutoff for central triples of unrestricted labels

[Main results and proof index](README.md)

## 1. Statement

Use [the marked-score setup](../xi/marked.md#1-statement) with the original hit radii, use of distinct centers, pointwise completion cap and one primitive normal per triple. Drop the assumptions on the marks and every lower bound on the pair heights. Put

```math
D=\max(x_1,x_2,x_3)/\gcd(x_1,x_2,x_3).
```

There is no restriction on the magnitudes of the labels.

**Theorem.** Fix $`\xi>0`$ and suppose every positive triple has $`D>N^{3+\xi}`$. The total expectation of the scores is $`o(1)`$ when either the minimum relation height tends to infinity or one list has energy $`o(N^3)`$.

It suffices to take $`0<\xi<1/10`$. The idea is to use both real size and divisibility for products along paths. They complement each other when the anchor label is small compared with the two other labels. Primes accounting for large private denominators have to be removed individually before we make the random partitions along a path.

## 2. Reduction to parallel vectors

We use [the marked proof](../xi/marked.md) with the original labels $`y_i=x_i`$. Take its normalization $`w`$ and suppose $`\sum w\gg N^2`$. We can assume the least $`h`$ tends to infinity as there, and can even suppose

```math
h\le N\log N
```

by $`w\le 1/h`$ and at most $`N^3`$ triples. Keep the grouping cutoff $`H_*=N^2`$.

Write $`G=\gcd(x_1,x_2,x_3)`$ and

```math
u_i=\gcd(x_j,x_k)/G,\qquad \{i,j,k\}=\{1,2,3\}.
```

Thus $`u_i\mid a_i`$ by the scalar equation. These letters here have no connection with group centers. The scalar equation also gives $`\max(x_i)\le 2h\max(x_j,x_k)`$ for each complementary pair. Consequently

```math
H(x_j,x_k)\ge D/(2h^2)>N^{1+\xi/2}. \tag{1}
```

This is enough for the many-group case, since in [§4 there](../xi/marked.md#4-when-there-are-many-groups) the only use of a larger height was to exclude parallel columns of ratio height at most $`N\exp(T^{31})=N^{1+o(1)}`$.

Hence we may use §§5–6 there in the remaining range, omitting only the sentence about nonparallelism and its justification. In particular we use the scale $`T\to\infty`$, $`B=\log T`$, the group-size parameter $`m`$, the vectors $`V_i=d_i X_{I_i}/(b_i Q_{I_i})`$, the frequent prime set $`\mathcal P`$ and

```math
|a_i|=D_i U_i C_i,\qquad D_i\mid b_i Q_{I_i},\qquad
|\log(D_i/m)|\le T^{615},\qquad \log(h/D_i)\le T^{620}.
```

Here $`D_i`$ is fixed at each label and unrelated to $`D`$. The weight after all the deletions of §6 is at least $`N^2 B^{-9}`$. The triples with nonparallel vector columns contribute less than $`N^2 B^{-10}`$ eventually. Otherwise the argument of §§7–8 applies to this subfamily alone, with the two retained-weight exponents adjusted from $`10,11`$ to $`11,12`$. On any other triple all three columns are parallel since none is zero and all coefficients are nonzero.

Thus we may retain at least $`N^2 B^{-10}`$ weight on parallel triples. As $`f(V_i)=x_i`$ for one linear functional, the vectors $`V_i/x_i`$ agree within each triple. Their minimum coordinate valuations $`s_i(p)`$ therefore differ precisely as those of the speeds. It follows that

```math
u_i=D_i U_i,\qquad
C_i=|a_i|/u_i. \tag{2}
```

Put $`W_i=D_i V_i`$. From the bounds through (6) of the marked proof, these rational vectors have common denominators per label and numerators of logarithmic size at most $`T^{625}`$. Indeed the denominator $`b_i Q_{I_i}/D_i`$ has this bound using the comparison of $`D_i,b_i`$ with $`m`$. Their denominators use only primes in $`\mathcal P`$, by the definition of $`D_i`$.

At each pair, take the ratio of any common nonzero coordinate of $`W_i,W_j`$. Its value is $`D_i x_i/(D_j x_j)`$. Thus $`H(x_i,x_j)\le N\log N\exp(T^{630})`$ by $`D_i\le h`$. Comparing with (1) gives

```math
\log N\le T^{631},\qquad H(x_i,x_j)\le\exp(T^{632})
  \quad\text{on these triples}. \tag{3}
```

This does not use any absolute size bound on the speeds.

## 3. An intermediate scale and admissible divisors

We prove that for every fixed $`c_0>0`$, the family with $`\max_i \log(h/D_i)\ge c_0 T`$ has weight below $`N^2 B^{-20}`$ eventually. Suppose otherwise. Take dyadic bands descending from $`\log(N\log N)`$ and pass to one common band

```math
S/2\le\max_i \log(h/D_i)\le S,
  \qquad c_0 T\le S\le\log(N\log N),\qquad H=\exp(S),
```

retaining at least $`N^2 B^{-22}`$ weight by (3). Here $`H`$ with no arguments denotes this new scale. In particular $`C_i,U_i\le H`$ and $`\log N=H^{o(1)}`$ with $`\log\log N=O(\log S)`$. We will use the [opposite divisor bound](../xi/test.md#2-a-fixed-slope-and-the-vector-bound)

```math
\sum_{x_i:\,d\mid C_i}w\le1/d \tag{4}
```

at each fixed complementary pair.

Delete edges where the part of $`C_i`$ on $`\mathcal P`$ exceeds $`\exp(T^{.1})`$, using (4) and the Rankin bound in [§7 of the marked proof](../xi/marked.md#7-small-minors-and-entropy). Moreover impose a bound $`\exp(\sqrt S)`$ on the part on primes up to $`P=\exp((\log S)^2)`$. Indeed the cost per pair by (4) is at most

```math
\exp(-\sigma\sqrt S)\prod_{p\le P}(1-p^{-1+\sigma})^{-1},
  \qquad \sigma=(\log S)^{-2},
```

which is negligible against any inverse power of $`B`$ since the logarithm of the product is $`O(\log\log P)`$. Call integers at most $`H`$ satisfying this latter restriction admissible. All divisors of any $`C_i`$ are admissible. Uniformly for $`1\le n\le\exp(S^{700})`$, the number of admissible divisors is $`H^{o(1)}`$. Indeed there are at most $`\exp(\sqrt S)`$ choices for the small prime part. The other part consists of at most $`S/(\log S)^2`$ prime factors with repetition, each with at most $`O(S^{700})`$ choices.

Deleting negligible weight we may suppose for all choices of the positions

```math
\gcd(C_i,x_j/\gcd(x_j,x_k))\le H^{o(1)}. \tag{5}
```

In fact at a fixed complementary pair the second argument has logarithm at most $`T^{632}`$ by (3), and every large gcd is itself an admissible divisor. Apply (4) and let the exponent threshold tend to zero sufficiently slowly. This also shows

```math
\gcd(C_j,C_k)\le H^{o(1)} \tag{6}
```

since this gcd divides $`x_i/G`$ by primitivity, and $`x_i/G`$ is the lcm of $`x_i/\gcd(x_i,x_j)`$ and $`x_i/\gcd(x_i,x_k)`$.

## 4. The modulus at a fixed anchor

We will recover the signed coefficient $`a_y/u_y`$ at each ordered pair $`(x,y)`$, where $`(x,y,z)`$ denotes the triple with positions permuted as necessary. This is the own coefficient of the second label at the anchor $`x`$. The graph at $`x`$ has moving vertices $`y,z`$ on the two sides and a weighted edge for each participating triple. Use

```math
X=\frac{x}{G u_y u_z},\qquad
n_v=\frac{v}{\gcd(x,v)},\qquad
M_v=\frac{x}{\gcd(x,v)D_v}
```

for each moving label $`v`$. These are positive integers. Indeed $`X`$ is integral since the $`u_i`$ are pairwise coprime and

```math
M_y=X U_y,\qquad M_z=X U_z.
```

The modified $`M_v`$ is fixed at that vertex independently of the edge. The known factor $`D_v`$ is crucial when $`S`$ is small compared with $`\log N`$.

In any subfamily of edges one may keep a proportion at least $`H^{-o(1)}`$ in weight so that in every connected component at every anchor of this role,

```math
M_*=\gcd_{v\text{ in the component}}M_v
\ \ge\ X^{1-o(1)} H^{-o(1)} \tag{7}
```

for every incident edge. This persists under further deletions and splitting into copies. Also $`M_*\mid X`$ on each edge by coprimality of $`U_y,U_z`$.

Here is a refinement of [freezing pair gcds](../freeze/paths.md). At a fixed anchor $`x`$ use $`t_p(v)=\nu_p(M_v)`$ for $`p\mid x`$. Set $`\rho=1/\log S`$. Independently at each such prime leave it active with probability $`\rho`$, and otherwise partition its valuations into singletons. At an active prime choose independently and uniformly an integer

```math
1\le j\le \lceil\log(10S)/\log(1+\rho)\rceil
```

and partition the integers into intervals of $`b_p=\lceil(1+\rho)^j\rceil`$ integers with uniform random offset modulo $`b_p`$. Let $`l_p(v)`$ be the lower end of the interval containing $`t_p(v)`$, increased to zero if negative. Define the loss

```math
L(v)=\sum_{p\mid x}(t_p(v)-l_p(v))\log p.
```

Keep an edge only if both endpoints agree in all the partitions and each endpoint satisfies

```math
L(v)\le \log U_v+6\rho S+4\rho\log M_v.
```

The criterion uses the edge-specific $`U_v`$. In any resulting component all the $`l_p(v)`$ are constant. Therefore each retained edge has

```math
\log M_*\ge\log M_y-L(y)
  \ge(1-4\rho)\log X-10\rho S,
```

giving (7).

To check survival put $`\Delta_p=|t_p(y)-t_p(z)|`$. Its weighted sum with weights $`\log p`$ is $`\log(U_yU_z)\le2S`$. When $`\Delta_p>0`$ require activity and choose the smallest available $`j`$ with $`(1+\rho)^j\ge(1+\rho)\Delta_p`$. The conditional chance of agreement is at least $`\rho/(1+\rho)`$. The interval difference $`b_p-1`$ is at most $`(1+\rho)^2\Delta_p`$. Hence, on agreement, the contribution to $`L(y)`$ is at most

```math
(\nu_p(U_y)+3\rho\Delta_p)\log p,
```

since the lower of the two valuations is $`\nu_p(X)`$. The bound with $`z`$ is identical. Over all these primes the required choices have probability at least $`\exp(-O(S\log\log S/\log S))`$, since their number is $`O(S/\log S)`$ by the elementary factorial bound for distinct prime factors.

The remaining primes still have their independent original laws and agree automatically. Their expected contribution to $`L(v)`$ is at most $`\rho\log M_v`$ at either of the two endpoints $`v`$. With probability at least $`1/2`$ both contributions are within four times their individual bounds. This proves the required retained weight by expectation.

## 5. Recovery at an ordered pair

**Claim.** For each ordered pair of roles there is a choice of lists of at most $`H^{o(1)}`$ own coefficients at each fixed pair of labels covering all edges except for $`o(N^2 B^{-100})`$ weight.

For fixed $`\zeta>0`$ suppose the edges with own coefficient load below $`H^{-\zeta}`$ at $`(x,y)`$ carry at least $`N^2H^{-o(1)}`$ weight on a subsequence. Call this much weight large. We may bin $`|a_i|,C_i`$ dyadically and assume, on a further subsequence,

```math
|a_i|=N^{\alpha_i+o(1)},\qquad C_i=N^{c_i+o(1)},\qquad
0\le c_i\le\alpha_i\le1.
```

Also bin $`\max(x,y,z)/x`$ dyadically through $`N^{10}`$, with one final bin for larger values, and write

```math
\min(N^{10},\max(x,y,z)/x)=N^{b+o(1)},\qquad
\lambda=(b+\min(\alpha_y,\alpha_z)-\alpha_x)_+.
```

If $`b=0`$ set $`\lambda=0`$ regardless of the coefficient sizes. All these choices cost at most powers of $`\log N`$, preserving largeness by (3). Apply §4 to this subfamily.

Use now [the local factor construction](../freeze/recovery.md#2-divisors-and-the-choice-of-local-factors) on these graphs with $`H=e^S`$, following the cited §2 after its freezing step. It uses only the degree bound, the divisor count of §3, (4), (6), and $`\log N=H^{o(1)}`$. No label size or comparability is needed, and $`S`$ can be of order $`\log N`$. Explicitly each vertex splits into at most $`H^{o(1)}`$ copies each with a fixed positive factor $`F_v\mid C_v`$ on its incident edges. Write

```math
a_v/u_v=F_v r_v
```

for the signed residual $`r_v`$ depending on the edge at a moving vertex. On the resulting large family we have $`\sigma,\eta\to0`$, $`\sigma\le\eta^2`$, $`\sigma S\to\infty`$, with

* degree at least $`H^{-3\sigma}`$ at every occupied copy,
* at most $`H^{-100\sigma}`$ weight there with any prescribed divisor $`d>H^\eta`$ of the own residual, and at most $`1/d`$ weight with divisor $`d\ge1`$ of the opposite residual,
* uniform $`|r_y|=H^{e_y+o(1)}`$, $`|r_z|=H^{e_z+o(1)}`$ with $`0\le e_y,e_z\le1`$, $`e_y\ge\zeta`$,
* at most $`H^{o(\sigma)}`$ admissible divisors of each integer through $`\exp(S^{700})`$.

As in the cited proof take the upper tolerance $`\eta`$ to zero sufficiently slowly to ensure all the input subpower losses fit the smallest threshold. The lower bound on $`e_y`$ follows since otherwise the original lightness bound times the number of copies and own residual values at each vertex would contradict largeness.

The two residual sizes are in fixed dyadic bands. The present weight is at least $`N^2H^{-o(\sigma)}`$ and there are at most $`NH^{\sigma+o(\sigma)}`$ copies on either side at each anchor. These bounds are obtained in the cited construction by absorbing the preliminary losses in the smallest threshold.

At a copy use $`q_v=F_v n_v`$. Equation (2) and the original relation, after division by $`G u_y u_z`$, give

```math
r_y q_y+r_z q_z=-(a_x/u_x) X u_x. \tag{8}
```

In particular

```math
r_y q_y+r_z q_z\equiv0\pmod {M_*}.
```

Use $`L=1`$ if $`\lambda=0`$. If $`\lambda>0`$, the dyadic bins allow us to take a common $`L=N^{\lambda+o(1)}`$ with

```math
\frac{|a_x|x}{\max(|a_y|y,|a_z|z)}\ll L^{-1}
```

uniformly. Indeed take the lower dyadic endpoints of $`\min(N^{10},\max(x,y,z)/x)`$ and $`\min(|a_y|,|a_z|)`$, multiply, and divide by the upper endpoint of $`|a_x|`$. The largest label is then among $`y,z`$. In this case (8) also gives

```math
\left|\log\frac{|r_y|q_y}{|r_z|q_z}\right|\ll 1/L.
```

Call two copies on the same side of the same component equivalent if they have the same

```math
q_v\bmod M_*,
  \qquad \lfloor L\log q_v\rfloor\quad(\lambda>0).
```

For $`\lambda=0`$ omit the second coordinate. Given a starting copy and both signed residuals of the next edge, there are at most $`H^{o(1)}`$ possible classes of the next copy. Indeed the congruence gives at most $`\gcd(|r_v|,M_*)\le H^{o(1)}`$ residues by (5), and the real test gives $`O(1)`$ possible integers.

In the current family further bin the sizes of both incident classes at a loss of at most $`(1+\log N)^{O(1)}`$. Fix common dyadic lower ends $`J_y,J_z`$ for these sizes. These data use the original classes before this last restriction. Prune copies with current degree below $`H^{-4\sigma}`$ until stable, at total cost at most $`2N^2H^{-3\sigma+o(\sigma)}`$. This leaves a large family and preserves all upper bounds. At each anchor and on each side $`v`$ there are at most $`NH^{\sigma+o(\sigma)}/J_v`$ possible endpoint classes, and at most $`2J_v`$ copies in any one of them.

## 6. Counting paths

Use the actual lower endpoints $`h_0,t_y,t_z`$ of the dyadic bins for $`h,|r_y|,|r_z|`$, respectively. Put

```math
\begin{aligned}
  g&=1-\log_N h_0,\quad E_v=1-\log_N J_v,\quad E=\min(E_y,E_z),\\
  R&=\log_N(t_y t_z),\qquad B_0=\max\{R,2(E-g)\}.
\end{aligned}
```

Then $`g\ge-o(1)`$, $`-o(1)\le E\le1`$, and $`R\ge(\zeta-o(1))S/\log N`$. With $`\alpha=\max_i\alpha_i`$ we have $`\alpha=1-g+o(1)`$. The frozen modulus satisfies

```math
m_*=\log_N(M_* L)\ge 1+\xi+2g+R-o(1). \tag{9}
```

Indeed in the last bin $`\lambda\ge9`$ suffices. Otherwise $`X\ge N^{3+\xi-b-\alpha_y-\alpha_z+c_y+c_z-o(1)}`$, while

```math
b-\lambda\le(\alpha_x-\min(\alpha_y,\alpha_z))_+,\qquad
\alpha_y+\alpha_z+(\alpha_x-\min(\alpha_y,\alpha_z))_+\le 2\alpha.
```

Use (7), $`c_y+c_z\ge R-o(1)`$ and $`\log_N L=\lambda+o(1)`$.

Start at any occupied copy on a side attaining $`E`$ and take length $`2k`$, where $`k\ge1`$ is least with

```math
k B_0\ge E+\xi/10.
```

Thus $`k=O_\zeta(\log N/S)`$. Impose the same [path gcd tests](../freeze/recovery.md#3-paths-from-a-fixed-copy), requiring each new residual to have gcd at most $`H^\eta`$ with the product of all earlier absolute residuals. The product of all residuals is polynomial in $`N`$ since $`kR=O(1)`$ by minimality and the dyadic factor losses satisfy $`2^{O(k)}=N^{o(1)}`$. At each step the excluded degree is at most $`H^{o(\sigma)}(H^{-100\sigma}+H^{-\eta})=o(H^{-4\sigma})`$ by the admissible divisor count on the earlier product. Hence the sum of products of weights is at least

```math
(H^{-4\sigma}/2)^{2k}=N^{-o(1)}. \tag{10}
```

All losses $`H^{o(1)}`$ or $`O(1)`$ per step accumulate to $`N^{o(1)}`$.

For a path let $`A,B'`$ be the signed products of departing and arriving residuals respectively. Then

```math
|A|,|B'|=N^{kR+o(1)},\qquad (A,B')\le N^{o(1)}.
```

Indeed adjoining a pair of residuals increases the gcd by at most their mutual gcd from (6) times both their gcds with the entire earlier product.

Every $`n_v`$ is a unit modulo $`M_*`$, as $`M_*\mid M_v`$. For successive moving copies with data $`F_j,n_j`$ ($`0\le j\le l=2k`$), multiplying these congruences gives

```math
\left(\prod_{j=1}^{l-1} F_j\right)
(A F_0 n_0-(-1)^l B' F_l n_l)\equiv0\pmod{M_*}.
```

At every occupied copy $`(F_j,M_*)\le H^{o(1)}`$ by (5). Indeed $`F_y\mid C_y`$ and $`M_*\mid X\mid x/\gcd(x,z)`$ on any incident edge, and likewise at $`z`$.

For two paths to the same endpoint class the ending $`q_v`$ coincide modulo $`M_*`$. Cross-multiplying the two congruences, then cancelling the interior products and the common $`F_0 n_0`$ at a gcd cost $`N^{o(1)}`$, shows that $`A_1 B'_2-A_2 B'_1`$ is divisible by an integer at least $`M_* N^{-o(1)}`$. Hence distinct ratios $`A/B'`$ are separated by at least $`M_*N^{-2kR-o(1)}`$. The ratios lie in an interval of length $`N^{o(1)}/L`$. For $`\lambda>0`$ the real estimate in §5 telescopes in logarithms with error $`O(k/L)`$ and the final $`\log q_v`$ varies by at most $`1/L`$. Each edge has opposite signs for its moving terms then. For $`\lambda=0`$ the assertion follows from the sizes. Thus one endpoint class gives at most

```math
N^{o(1)}(1+N^{2kR-m_*})
```

ratios. Each ratio gives $`N^{o(1)}`$ choices of the two products by their gcd bound, and each product gives $`N^{o(1)}`$ ordered signed lists by the admissible divisor count.

For fixed lists of both departing and arriving residuals, the total weight of one step into side $`v`$ from any current copy is at most

```math
\min\{1/t_v,\ H^{o(1)}J_v/h_0\}. \tag{11}
```

The first bound is (4). For the second use §5 to list target classes. There are at most $`2J_v`$ copies per class and one possible edge per pair of copies since there is one relation per triple. Every edge has weight at most $`1/h_0`$. Over a pair of consecutive steps this gives at most $`H^{o(1)}N^{-B_0}`$, since $`E_y+E_z-2g\ge 2(E-g)`$. Iterating from the last step back, the weight for fixed lists is at most $`N^{-kB_0+o(1)}`$, without restricting the endpoint.

Summing over classes, ratios and lists gives an upper bound for (10) of

```math
N^{E-kB_0+o(1)}(1+N^{2kR-m_*}).
```

The first exponent is at most $`-\xi/10+o(1)`$. For $`k=1`$ use $`E+2R-B_0\le1+R`$ in (9). For $`k\ge2`$ we have $`R\le B_0<E+\xi/10\le1+\xi/10`$. Hence

```math
\begin{aligned}
  E+k(2R-B_0)
  &\le E+(k-1)B_0+2R-B_0\\
  &\le 2E+\xi/10+2R-B_0\\
  &\le 2g+\xi/10+2R
    \le 2g+1+\xi/5+R.
\end{aligned}
```

This also gives a power saving by (9), contradicting (10).

For each fixed $`\zeta`$ there is accordingly a power saving in $`H`$ for the original light family, using a diagonal sequence otherwise. Letting $`\zeta`$ decrease to zero sufficiently slowly and listing all own coefficients of load at least $`H^{-\zeta}`$ proves the claim at the start of §5, by the pair cap.

## 7. Entropy after recovery

Impose all six own-coefficient lists. Each includes the signs and has size $`H^{o(1)}`$. In particular at a fixed pair $`x_j,x_k`$ the two values $`C_j,C_k`$ at the pair cost $`o(S)`$ in entropy. Write $`A_i=a_i/D_i`$ for the three signed integers. Given in addition $`U_1,U_2,U_3`$ and the signs, we know $`A_j,A_k`$. Now

```math
A_i W_i=-A_j W_j-A_k W_k
```

with nonzero right hand side. Clear the denominators on the right, which use only primes from $`\mathcal P`$, and take any resulting nonzero integer coordinate. It is of logarithmic size at most $`S^{700}`$ by the bounds for $`W_j,W_k`$ and $`|A_j|,|A_k|\le H`$. The vector $`W_i`$ is integral at every prime outside $`\mathcal P`$, so the part of $`C_i`$ outside $`\mathcal P`$ divides this integer. It is admissible. The part on $`\mathcal P`$ is at most $`\exp(T^{.1})`$. Hence the remaining $`C_i`$ also costs $`o(S)`$ in entropy conditional on this information.

Classify the slopes on original pairs as in [the marked proof, §7](../xi/marked.md#7-small-minors-and-entropy), with threshold $`T^{-10000}`$ between light and nonlight. For nonlight slopes impose $`U_i\le\exp(T^{.1})`$ opposite the pair, by the same fixed-slope congruence argument. Keep one common pattern $`I`$ of light positions with at least $`N^2 B^{-23}`$ weight.

Apply the proof of [entropy after removing known factors](../rescaled-triples/entropy.md), with the changes of constants in the marked proof and the following modifications. Use the same partition into blocks and their probability laws. Set

```math
U=\mathbb E\sum_{i\in I}\log U_i\le3S,\qquad
H_0=S,\qquad\eta=10^{-6}.
```

In each block,

```math
\sum_{\{j,k\}} H_{\mathrm{ent}}((U_1,U_2,U_3)\mid x_j,x_k)
  \le (1-\eta/2)U+o(S). \tag{12}
```

Here $`H_{\mathrm{ent}}`$ denotes natural entropy. To see this, use the earlier proof as follows.

* In its §3 at a nonlight pair the own values $`C_j,C_k`$ have $`o(S)`$ entropy by the lists. The slope costs $`O(\log T)`$ and the opposite $`U_i`$ has logarithm $`\le T^{.1}=o(S)`$. Thus that pair still costs $`o(S)`$. If there is a single light position, the indicated reference law costs at most $`(1-\eta)U+O_\eta(T^{2000\eta})`$ for its $`U_i`$.
* With two or three light positions the proof of its §5 uses only $`\log\max|A_i|\le S`$ in the determinant bound. Equal slopes still contribute negligibly by the chosen constants, as $`|\mathcal P|\le T^{2000}`$, useful primes are at most $`\exp(T^{620})`$ and the squared-probability estimate has the factor $`B^{600}T^{-10000}`$.
* In its §6 the total $`F`$ is at most $`T^{.05}+20U/\log T=O(S/\log T)`$. Thus $`F\log B=o(S)`$ and $`F\log(C B^{2000} S/F)=o(S)`$ directly. The main cost is at most $`(1-\eta)U+O_\eta(T^{2000\eta})`$, and the cost of encoding positive exponents is at most $`3\eta U/100+O_\eta(F)`$. This proves (12).

By the lower bound in §2 of the entropy proof, the coefficients at fixed pair have conditional entropy at least $`\mathbb E\log h-O(\log B)`$. Their upper bound uses the $`U_i`$, signs and $`C_i`$ as above and the opposite $`D_i`$ with cost $`\mathbb E\log D_i+O(\log T)`$. Summing and applying (12) gives

```math
\mathbb E\sum_i\log(h/D_i)\le(1-\eta/2)U+o(S).
```

The left side is at least $`U`$ and at least $`S/2`$ by the band selection. This is impossible, proving the assertion at the start of §3.

## 8. Final regrouping

Thus on at least $`N^2 B^{-11}`$ weight we have $`\log(h/D_i)\le s`$ for all positions, with $`s=o(T)`$ chosen by letting $`c_0`$ decrease slowly. Increase $`s`$ if necessary to be at least $`T^{.3}`$. Use [the regrouping calculation](../xi/marked.md#8-regrouping), replacing $`T^{.15}`$ by $`s`$ and $`T^{.3}`$ by $`\sqrt{sT}`$. The latter tends to infinity faster than $`s`$, absorbs the same prime-set cost and is still $`o(T)`$. The resulting number of adjusted slopes is at most $`\exp(o(T))`$, contradicting their upper loads $`e^{-T}m_2m_3`$ per group pair and the retained weight. This proves the theorem.
