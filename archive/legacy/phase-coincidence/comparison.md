# The two sets of allowed primes

[Exchange](exchange.md) · [Counting products](products.md) · [Conclusion](finish.md)

## 1. Testing at a single place

Continue with one phase and [the common lattice](exchange.md#2-a-common-lattice). For $`p\in I\setminus C_d`$ put $`l=l(p)`$ and use the following module at that place, expressed in source coordinates:

```math
B_p=
\begin{cases}
  K_l(X),&p\mid d,\\
  p^{-1}K_l(D_pX),&p\nmid d.
\end{cases} \tag{16}
```

In both cases

```math
dK_l(X_0)\subset B_p,\qquad
[B_p:dK_l(X_0)]=l.
```

Indeed the array starting from the bottom compares $`dK_l(X_0)`$ to $`K_l(X)`$, with one index $`l`$ if $`p\mid d`$ and equality otherwise, by the exclusion of $`C_d`$. In the second case use also the upward array at $`p`$.

For the corresponding $`B'_p`$ defined at the target using $`q`$, we have

```math
B'_p=(q/d) B_p\qquad (p\notin C_d\cup C_q). \tag{17}
```

To see this, write $`g=(q,d),Q=q/g,D'=d/g`$. The configurations $`D_Q X,D_{D'}X'_q`$ differ by an integral translation of their finite coordinates. If $`p\mid qd`$, compare their modules at $`l`$ directly. On the source side the comparison gives $`Q B_p`$. Indeed if $`p\mid d`$, it is absent from $`Q`$ and all changes in $`Q`$ at $`l`$ are scalar. Otherwise $`p\mid Q`$, so first adjoining $`p`$ and then the remaining factors gives $`(Q/p)K_l(D_pX)`$. The target side similarly gives $`D' B'_p`$. If $`p\nmid qd`$, compare instead $`D_{pQ}X,D_{pD'}X'_q`$. Their modules are $`pQ B_p,pD' B'_p`$ respectively. All products used in either upward array are squarefree. This proves (17).

For a rational row $`v\in\mathcal M^*`$ define

```math
R(v)=\{p\in I\setminus C_d:v\text{ is integral on }B_p\}.
```

The set and its defining modules use only the source. In particular the place function (14) does not need the replacement product. For every $`p`$ this integrality test is a subgroup of index $`l(p)`$ in $`\mathcal M^*`$ when $`p\in I\setminus C_d`$. Tests at distinct places have product index. These assertions follow by local duality and the Chinese remainder theorem, since the completion of $`\mathcal M`$ at $`l`$ is $`dK_l(X_0)`$.

## 2. Reading the target returns

Fix a sufficiently large norm bound $`B`$. All estimates are simultaneous for nonzero integral rows $`w'`$ of norm at most $`B`$ at the target. The pulled row

```math
v=(q/d)w'
```

belongs to $`\mathcal M^*`$ by the inclusion $`q\Gamma(X_0)\subseteq\Gamma(X'_q)`$. Its source norm is at most $`2B`$ by the body scaling in [Exchange §2](exchange.md#2-a-common-lattice) and $`q/d\le2`$. Denote the prime factors of $`q`$ by $`A'`$. We have

```math
A'\setminus C_d\subseteq R(v), \tag{18}
```

since none of $`A'`$ is in $`C_q`$ by distinctness of their places, and at these primes $`B'_p=K_l(X'_q)`$.

At $`p\in I`$ outside $`A'\cup C_q\cup C_d`$, membership in $`R(v)`$ is equivalent by (17) to $`w'/p`$ being integral on $`K_{l(p)}(D_pX'_q)`$. This is exactly the return condition, including irregular returns, since all other places have scalar changes in the upward array starting at the target. By the [ordinary counts](returns.md#3-counting-in-blocks) and (15), with vanishing discards we obtain

```math
|R(v)\mathbin\triangle
(A'\cup\mathcal R_T(w';X'_q))|=o(H). \tag{19}
```

The two sets in that union have only $`o(H)`$ common primes. Indeed for the target component, before sampling agreements, take the union of the return sets of all the bounded integral rows, restricted to $`I_*`$. Its reciprocal sum in ordinary probability is $`o(H)`$, by (8), finiteness of the number of rows and the lower cutoff $`H^2`$. Use the same rarity test as in [Exchange §3](exchange.md#3-repeated-places) to remove their agreements.

Fix the blocks of [Products](products.md#1-statement) and put

```math
R_0(v)=\{p\in R(v):p\in\bigcup_j B^{\mathrm{block}}_j,\ l(p)=p\},
```

where $`B^{\mathrm{block}}_j`$ denotes the prime block called $`B_j`$ there, distinct from the modules in (16). Then outside vanishing loss,

```math
\begin{aligned}
  |R(v)|&=2H+o(H),\\
  |R_0(v)\cap B^{\mathrm{block}}_j|&=2\Delta+o(H)
    \quad(1\le j\le J).
\end{aligned} \tag{20}
```

Indeed the count of $`A'`$ in each block is $`\Delta+o(H)`$ by the Haar displacement bound and Mertens' estimate. Its members have $`l(p)=p`$ with $`o(H)`$ exceptions by (15). Outside $`A'`$, every regular return at the target in the array has $`l(p)=p`$ by (14). Use (19) and the ordinary counts again.

## 3. Counting all source rows

Write $`J_0`$ for all primes in our blocks that belong to $`I\setminus C_d`$ and have $`l(p)=p`$. With vanishing discards

```math
\sum_{p\in J_0}1/p=H_0+o(H). \tag{21}
```

Indeed the source upward array gives $`l(p)=p`$ at regular primes outside $`d`$. Irregular primes have reciprocal sum $`o_{\Pr}(H)`$ by [Returns §2](returns.md#2-fixed-changes) and absolute continuity. The exclusions from $`I`$, the $`O(H)`$ factors of $`d`$ and (15) suffice for all other omissions by the lower cutoff. We impose the covolume and shortest-vector bounds of [the simultaneous congruence count](../phase-siegel/short.md#2-many-simultaneous-congruences) on $`\mathcal M`$ at the source, with this $`\epsilon`$. These apply also with our intersected lists since $`d`$ is the full product on $`I_*`$ off the negligible exclusions. Use deterministic error bounds in these cuts and in (15), (19)–(21), enlarging until they hold off a loss tending to zero.

For any fixed source passing these cuts and prescribed set $`F\subseteq J_0`$ of size at most $`3H`$, we claim

```math
\#\{v\in\mathcal M^*:\|v\|_2\le 2B,\ R_0(v)=F\}
  \le \frac{d}{P_F}\exp(-H_0+o(H)),
  \qquad P_F=\prod_{p\in F}p. \tag{22}
```

Take a fixed nonnegative smooth compactly supported majorant $`f`$ of the indicated ball. For each $`G\subseteq J_0\setminus F`$ of size at most $`100H`$, the condition $`R_0(v)\supseteq F\cup G`$ imposes index $`P_F P_G`$ by §1. With weight $`f`$ the number satisfying it equals

```math
\frac{\operatorname{covol}(\mathcal M)}{P_F P_G}
  \left(\int f+O(e^{-10H})\right)
```

by the cited congruence count with constant $`103`$ there. Apply upper inclusion-exclusion on $`G`$ to the largest even order at most $`100H`$. After taking out the common factor $`\operatorname{covol}(\mathcal M)/P_F`$, the total error is $`O(e^{-10H}\exp(H_0+o(H)))`$ by (21). The coefficient of $`\int f`$ differs from $`\prod_{p\in J_0\setminus F}(1-1/p)`$ by at most

```math
\sum_{j\ge 99H}(2H)^j/j!\le e^{-10H}
```

for large $`H`$. That product is at most $`\exp(-H_0+o(H))`$ uniformly by (21) and the size bound on $`F`$. Together with $`\operatorname{covol}(\mathcal M)=d\exp(o(H))`$ this proves (22).

Consequently by [the weighted count (7)](products.md#4-unordered-sets) the number of possible source rows satisfying the bound on the norm and (20) is at most

```math
d\exp((1-2\log 2)H_0+o(H)). \tag{23}
```

Among them those where $`R_0(v)`$ fails (3) number at most this bound times $`e^{-6H}`$.
