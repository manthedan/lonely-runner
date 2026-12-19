# Using path products as coefficients of new equations

[Main results and proof index](README.md)

The input is the [counting estimate below the physical height](shorter-count.md). The remaining dependencies are the elementary local pruning and entropy estimates in [Freeze](../freeze/README.md). The endpoint count here uses the sizes of the actual coefficients of a new integer equation.

## 1. Weighted statement

Fix $`0<\kappa<.01`$, put $`C_*=100/\kappa`$, and take $`0<\tau_0<.001`$ sufficiently small for the [counting lemma](shorter-count.md#1-statement). Let $`\xi>0`$ satisfy

```math
1/(1/3+\xi)\ge3-\tau_0/200. \tag{1}
```

In each of three roles take at most $`N`$ distinct positive integers at most $`N^{4/3+\xi}`$. Assume that no centered symmetric integer generalized arithmetic progression of rank at most two and volume $`\le N^{1+\kappa}`$ contains $`N^{1-\kappa}`$ labels of any one role. Each positive-weight ordered triple $`(x,y,z)`$ has one primitive integer relation

```math
ax+by+cz=0,\quad abc\ne0,\qquad h=\max(|a|,|b|,|c|).
```

Require that every pair of labels in it has height $`\max(x,y)/(x,y)\ge N^{1+\kappa/30}`$, and similarly for the other pairs. Uniformly over these triples let

```math
(\log N)^{1/2000}\le\log h=o(\log N).
```

In the notation of [Freeze](../freeze/README.md#1-the-setting), normalize by

```math
G=(x,y,z),\quad u_x=(y,z)/G,\quad
u_y=(x,z)/G,\quad u_z=(x,y)/G,\qquad
a'=a/u_x,\quad b'=b/u_y,\quad c'=c/u_z.
```

The $`u_i`$ are pairwise coprime and $`a',b',c'`$ are integers by the relation. Suppose $`0\le w(x,y,z)\le 1/h`$ and for every fixed $`x,y`$ and positive integer $`d`$,

```math
\sum_{z:\ d\mid c'} w(x,y,z)\le 1/d, \tag{2}
```

with all permutations. In particular every pair has load at most one.

**Theorem.** Under these hypotheses $`\sum w=o(N^2)`$.

## 2. Preparation and the recovery problem

Suppose the conclusion fails on a subsequence. Apply [Freeze preparation](../freeze/preparation.md) with $`\epsilon=1/2000`$ and (2). There is a band

```math
T/2\le\log h\le T,\qquad (\log N)^{1/2000}\le T=o(\log N),
  \qquad H=\exp T,\quad B=\log T
```

with weight at least $`N^2/B^2`$. Here $`H`$ denotes a subpower coefficient scale. After negligible deletions the remaining weight is at least $`N^2/(2B^2)`$ and the following hold.

* In each triple the largest label is at most $`H^4`$ times the smallest.
* Each normalized absolute coefficient is admissible. This means it is at most $`H`$ and its part supported on primes at most $`\exp(B^2)`$ is at most $`\exp(T/B)`$. Uniformly every nonzero integer of absolute value at most $`N^{10}`$ has $`H^{o(1)}`$ admissible divisors. Any divisor of an admissible integer is admissible.
* We have $`(a',yz),(b',xz),(c',xy)\le H^{o(1)}`$, and in particular $`(b',c')\le H^{o(1)}`$ since this last gcd divides $`x`$. The analogous pairwise bounds also hold.

These steps of Freeze use no lower bound on the reduced pair heights. They use the opposite divisor estimate, polynomial label sizes, $`w\le1/h`$, and primitivity. In particular the fixed-slope bound of its preparation §2 continues to hold on every further subfamily of this prepared family.

For each ordered pair of positions, say $`x,y`$, put

```math
L(x,y;d)=\sum_{z:\ b'=d}w(x,y,z).
```

We prove the analogue of [Freeze recovery (3)](../freeze/recovery.md#1-statement). For each fixed $`\zeta>0`$, for some $`\epsilon_\zeta>0`$,

```math
\sum_{x,y,z:\ L(x,y;b')<H^{-\zeta}}w(x,y,z)
  \ll N^2 H^{-\epsilon_\zeta}. \tag{3}
```

Here the load is measured on the prepared family. The six choices of ordered positions will use the same argument.

## 3. Local factors and the choice of path length

Suppose (3) fails, restricting to a further subsequence on which the indicated triples have weight at least $`N^2 H^{-o(1)}`$. Keep only these triples. Apply [Freeze paths](../freeze/paths.md), then [Freeze recovery §2](../freeze/recovery.md#2-divisors-and-the-choice-of-local-factors), at anchor $`x`$. The hypotheses used through that section are the polynomial bound on the labels, $`u_i\le H`$, the uniform admissibility and gcd bounds above, (2), and the low loads on the chosen triples. The lower bound of $`N^{2+\nu}`$ on pair heights in the setting of Freeze recovery enters its proof only at (7) in §3, which we replace here.

For clarity we record the consequences used. Regard a triple as a weighted edge joining $`(x,y)`$ to $`(x,z)`$. Make copies of the vertices indexed by local factors $`F_y\mid b'`$ or $`F_z\mid c'`$, with each retained edge assigned to exactly one copy at each end. Write $`r_y=b'/F_y,\ r_z=c'/F_z`$ for the two signed residuals of the edge. The factors are positive. The total weight remains at least $`N^2 H^{-o(1)}`$ and the following hold.

* There are slowly decreasing $`\eta,\sigma>0`$ with $`\sigma\le\eta^2`$ and $`\sigma T\to\infty`$. Every occupied copy has degree, defined as its sum of incident weights, between $`H^{-3\sigma}`$ and $`1`$. The weight with the own residual divisible by any $`d>H^\eta`$ is at most $`H^{-100\sigma}`$. The weight with the opposite residual divisible by $`d`$ is at most $`1/d`$ for all $`d\ge1`$, by (2). The admissible divisor count in §2 above is $`H^{o(\sigma)}`$.
* Uniformly $`|r_y|=H^{e_y+o(1)},\ |r_z|=H^{e_z+o(1)}`$ for $`0\le e_y,e_z\le1`$ after choosing common bands and a subsequence. We have $`e_y\ge\zeta`$ by the low loads and the bound of $`H^{\sigma+o(\sigma)}`$ on the number of copies at a vertex. Thus $`E=(e_y+e_z)/2>0`$.
* For a moving label $`v`$ put

```math
M_v=x/(x,v),\qquad n_v=v/(x,v),\qquad
M_*=\gcd_{v\text{ in the component}} M_v.
```

Then $`M_*\ge M_v N^{-o(1)}`$ at every vertex of this component. This statement of the freezing lemma persists under splitting and further pruning.

At least $`N^{2-o(1)}`$ distinct starts $`(x,y)`$ are occupied since the total weight at all copies of any original pair is at most one. Fix one occupied starting copy for each. Restrict the starts, without restricting subsequent moves, to a common dyadic band for $`M_y`$ retaining $`N^{2-o(1)}`$ starts. Passing to a subsequence, write

```math
M_y=N^{1+\alpha+o(1)},\qquad
\kappa/30\le\alpha\le1/3+\xi.
```

The lower bound uses the pair heights and the comparability within $`H^4`$ of labels on an edge. Every moving vertex in the same component satisfies $`M_v=N^{1+\alpha+o(1)}`$ by freezing and $`n_v=N^{1+\alpha+o(1)}`$ since it is within a factor $`H^4`$ of $`M_v`$.

Use

```math
\delta=\frac{\alpha}{1+\tau_0},\qquad
m=(\delta+o(1))\,\frac{\log N}{ET}
  \quad\text{even}. \tag{4}
```

Rounding is harmless since $`T=o(\log N)`$. Unlike in the original recovery argument we will count many endpoint equations at once.

## 4. Weight of paths and of a specified product

From each chosen copy take alternating walks of length $`m`$ with weight equal to the product of the edge weights. At every step require that each of the two new residuals have gcd at most $`H^\eta`$ with the product of the absolute residuals from all earlier steps. That product is at most $`H^{m(2E+o(1))}=N^{2\delta+o(1)}\le N^{10}`$. Any violating gcd is admissible. By §3 the excluded degree at a step is at most

```math
H^{o(\sigma)}(H^{-100\sigma}+H^{-\eta})=o(H^{-3\sigma}).
```

Thus the sum of weights from every start lies between $`(H^{-3\sigma}/2)^m=N^{-o(1)}`$ and one. The lower equality uses $`m=O(\log N/T)`$, not a bounded path length.

Let $`S`$ be the signed product of the departing residuals and $`R`$ that of the arriving residuals. Alternation gives

```math
|S|,|R|=N^{\delta+o(1)},\qquad (S,R)\le N^{o(1)}. \tag{5}
```

For the gcd, at any one step with old products $`s,r`$ and new residuals $`a,b`$,

```math
(sa,rb)\le(s,r)(a,b)(a,sr)(b,sr),
```

by comparing valuations. The two latter factors are each at most $`H^\eta`$ by construction and the within-step gcd is $`H^{o(1)}`$ by §2. This gives (5) including repeated prime powers.

For a fixed start and **any prescribed signed integer $`R`$**, the sum of weights of all such paths with that arriving product is at most

```math
N^{-\delta+o(1)}. \tag{6}
```

Indeed each arriving residual is an admissible divisor of $`|R|`$ up to sign. The number of ordered lists of them is at most $`(2H^{o(1)})^m=N^{o(1)}`$. Fix one list $`\rho_1,\ldots,\rho_m`$. At step $`j`$ the incident weight with arriving residual $`\rho_j`$ is at most $`1/|\rho_j|`$ by (2) since $`|\rho_j|`$ divides the normalized opposite coefficient. Each edge leads to a single copy. Bounding recursively from the last step backwards gives total weight at most $`\prod_j |\rho_j|^{-1}=1/|R|`$ for this list. This includes all intermediate vertices and even allows us to drop the endpoint restriction when bounding the weight.

## 5. Producing equations at the endpoints

At any edge put

```math
X_0=x/(G u_y u_z),\quad Y_0=y/(G u_x u_z),\quad
Z_0=z/(G u_x u_y).
```

These are integers satisfying $`a'X_0+b'Y_0+c'Z_0=0`$. We have $`M_y=X_0u_y,\ M_z=X_0u_z,\ n_y=Y_0u_x,\ n_z=Z_0u_x`$. Thus $`M_*\mid X_0`$ since $`u_y,u_z`$ are coprime, and

```math
r_y F_y n_y\equiv-r_z F_z n_z\pmod{M_*}.
```

Write $`v_0,\ldots,v_m`$ for the successive labels and $`F_0,\ldots,F_m`$ for their copy factors. For the first $`j`$ steps write $`S_j,R_j`$ for the departing and arriving products, respectively. Then

```math
S_j F_0 n_{v_0}\equiv (-1)^j R_j F_j n_{v_j}\pmod{M_*}.
```

Indeed multiply the identity at $`j-1`$ by the new departing residual and use the one-edge congruence to replace that residual times $`F_{j-1}n_{v_{j-1}}`$. No division by a local factor is needed, even when many consecutive factors share a prime power with $`M_*`$. Since $`m`$ is even,

```math
C=\frac{S F_0 n_{v_0}-R F_m n_{v_m}}{M_*}
```

is integral. Set

```math
A_1=-C,\qquad A_2=S F_0 M_{v_0}/M_*,\qquad
A_3=-R F_m M_{v_m}/M_*.
```

These are integers, with $`A_2A_3\ne0`$, and satisfy

```math
A_1 x+A_2 v_0 +A_3 v_m=0,\qquad
\max_i |A_i|\le N^{\delta+o(1)},\quad
(A_2,A_3)\le N^{o(1)},\quad R\mid A_3. \tag{7}
```

The identity follows from $`M_v v=x n_v`$. For the sizes use the bounds above, $`F_j\le H`$, and (5). For the gcd use (5) and the subpower bounds on $`F_0 M_{v_0}/M_*`$ and $`F_m M_{v_m}/M_*`$.

The case $`C=0`$ costs at most $`N^{-\delta+o(1)}`$ per start. Indeed $`|A_3|/(A_2,A_3)`$ then divides $`v_0`$, so there are only $`N^{o(1)}`$ possibilities for $`A_3`$ by the divisor bound and (7), and hence $`N^{o(1)}`$ possibilities for $`R`$. Apply (6). Discarding this case leaves weight $`N^{2-o(1)}`$ over all the chosen starts. Each particular record $`(x,v_0,v_m;A_1,A_2,A_3)`$ has weight at most $`N^{-\delta+o(1)}`$ by the same divisor bound on $`R\mid A_3`$ and (6). Here we used that the pair $`(x,v_0)`$ fixes the starting copy. No uniqueness of the path or the endpoint copy is needed.

## 6. Counting the new equations

For each retained path let $`g=(x,v_0,v_m)`$. We have

```math
x/g=\operatorname{lcm}(M_{v_0},M_{v_m})
  =N^{1+\alpha+o(1)}.
```

The lcm identity follows by valuations. Its size follows since both factors are $`N^{1+\alpha+o(1)}`$ and their gcd is at least $`M_*`$. The two other labels after division by $`g`$ have the same size up to $`N^{o(1)}`$ by comparison with the anchor.

We must fix $`g`$ before using the counting lemma on three lists of size at most $`N`$. Let $`n_g`$ count all labels in the three roles divisible by $`g`$, with roles counted separately. Then $`\sum_g n_g\le N^{1+o(1)}`$ by the divisor bound. The retained weight at a given $`g`$ is at most $`n_g^2`$ since $`g\mid x,v_0`$ and each start has total weight at most one. For $`\rho_N\downarrow0`$ sufficiently slowly the total at $`n_g<N^{1-\rho_N}`$ is negligible compared with the retained weight, since it is at most $`N^{1-\rho_N}\sum_g n_g`$. There are only $`N^{o(1)}`$ other choices. Fix $`g`$ and three dyadic bands of the divided labels retaining weight $`N^{2-o(1)}`$.

The bound per record in §5 now gives at least $`N^{2+\delta-o(1)}`$ distinct records. Division of all three labels by this fixed $`g`$ is injective and makes their triple primitive. The roles are sublists of the divided anchor list and twice the divided $`y`$ list, since $`m`$ is even. Each inherits the progression exclusion by multiplication back by $`g`$.

Choose $`X=N^{\delta+o(1)}`$ at least the largest coefficient magnitude in the retained records, using the uniform bounds in (7). The divided dyadic bands are $`(Nh_i/2,Nh_i]`$ with

```math
h_i=N^{\alpha+o(1)}=X^{1+\tau_0+o(1)},\qquad
  \lim\log_X N=1/\delta=(1+\tau_0)/\alpha.
```

By (1) and §3 the limit lies between $`(1+\tau_0)(3-\tau_0/200)>3+2.99\tau_0`$ and $`2C_*`$. By (7) each coefficient triple has gcd $`N^{o(1)}<X^{1-\tau}`$ for any fixed $`0<\tau<\kappa/10^4`$. The [counting lemma](shorter-count.md#1-statement) bounds the number of these records by $`O(N^2 X^{1-c})`$ for some $`c>0`$, contrary to the lower bound $`N^2 X^{1-o(1)}`$. This proves (3).

## 7. Finishing the weighted theorem

Take $`\zeta\downarrow0`$ sufficiently slowly in (3), for all six ordered pairs. Discard their exceptional sets with negligible loss relative to $`N^2/B^2`$. By (2) the possible own coefficients at every ordered pair now form a list of size $`H^{o(1)}`$. At fixed $`x,y`$ and given $`u_x,u_y,u_z`$, the two lists for $`a',b'`$ allow only $`H^{o(1)}`$ choices for $`a,b`$. For each choice, $`c'`$ is an admissible signed divisor of the nonzero integer $`ax+by`$, so there are only $`H^{o(1)}`$ choices for $`c'`$ and hence for $`z`$.

This is the pair completion input of [Freeze counting](../freeze/counting.md). All the hypotheses used there are now available. The retained weight is at least $`N^2/(3B^2)`$, all pair loads are at most one, the fixed-slope estimate of preparation §2 persists, $`u_i\le h`$, $`w\le1/h`$, and the labels are polynomially bounded. The remainder of that argument has no pair height requirement. Specifically its expanding block, valuation estimates (3)–(5), and three applications of the divisor count (6) give on a final dyadic band for $`h`$ with lower endpoint $`h_0`$

```math
h_0^3\le\exp(o(T))\,h_0^{3(1-\eta_*)}
```

for a fixed $`\eta_*>0`$. Since $`\log h_0\ge T/2-O(1)`$, this is a contradiction. The weighted theorem follows.
