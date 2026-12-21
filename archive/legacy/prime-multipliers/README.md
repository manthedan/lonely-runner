# Prime factors in weighted short relations

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In the [weighted triple problem](../relative-heights/README.md#1-statement) we obtain a power saving up to the square-root scale, away from the linear threshold, when every coefficient has only sufficiently small prime factors. In fact it suffices to restrict **one** coefficient if the list in that position has a fixed power saving in additive energy. At high counts we project both unrestricted positions at once. The determinant of a projected pair recovers a divisor of the restricted coefficient up to subpower ambiguity.

Use $`[v]=\lim\log_N|v|`$ for a limiting exponent as $`N\to\infty`$, passing to subsequences as needed. Use $`\lesssim,\gtrsim,\asymp_*`$ for comparisons allowing uniform $`N^{o(1)}`$ factors. All heights and scales are polynomially bounded. Write $`P^+(n)`$ for the largest prime factor of $`|n|`$, with $`P^+(\pm1)=1`$.

## 1. A multiplier graph

Fix an integer $`m\ge4`$ and use the [branch threshold](../branch-paths/README.md#1-results)

```math
\alpha_m=(3-10^{-5}m^{-4})^{-1}.
```

Take scales

```math
0<[h]\le (m-2)/3,\quad 0<[P]<1/2,
  \qquad Y=Nh,\quad X=YP,\quad K=h P^2.
```

Take $`\asymp_*K`$ rows $`x`$ on the circle spaced by $`\gtrsim1/X`$ and satisfying the [assignment bound](../dense-completion/assignments.md#1-an-assignment-ratio) at $`(X,K)`$ with a fixed power saving.

At each row take $`\asymp_*\ell`$ distinct positive integer labels $`p\asymp_* P`$, requiring $`p x`$ to belong to one fixed collection of $`\lesssim h\ell^2`$ bins from an equal partition of width $`\asymp_*1/Y`$. Call each pair $`(x,p)`$ an edge.

**Theorem 1.** Suppose $`[\ell]>0`$. For some fixed $`\eta>0`$ all but at most $`N^{-\eta}K\ell`$ edges have

```math
P^+(p)>N^{\alpha_m+\eta}. \tag{2}
```

For every fixed $`\epsilon>0`$ the cofactor $`p/P^+(p)`$ belongs to a list of at most $`N^\epsilon`$ values depending only on the row, apart from a power-saving proportion of edges. On a subsequence there is also a graph with the same $`N,h`$, prime labels of a common scale $`B`$ with $`[B]>\alpha_m`$, and the same degree up to subpowers. Here $`B`$ replaces $`P`$ throughout the graph assumptions.

See [the two-factor proof](split.md). Its first step applies to every chosen divisor $`d\le\sqrt p`$ on the edges.

## 2. Absolute harmonic tests

Take $`m,h,P,Y,X,K`$ as in §1. Let $`V`$ be a set of at most $`N`$ distinct integers in $`[-Y,Y]`$. For arbitrary weights of absolute value at most one put

```math
F(t)=N^{-1}\sum_{v\in V} b_v e(vt),\qquad
H_P(t)=\sum_{p\in\mathcal M}|F(pt)|,\qquad e(t)=\exp(2\pi i t),
```

where $`\mathcal M`$ is any set of nonzero integers with $`|p|\lesssim P`$. Let $`S`$ be a measurable subset of the circle with normalized measure $`|S|\lesssim P/N`$.

**Theorem 2.** One has $`\int_S H_P^2\lesssim P/N`$. Suppose further that $`S`$ satisfies [the continuous assignment bound](assignment.md) at $`(X,K)`$ with a fixed power saving, that $`P^+(p)\le N^{\alpha_m+o(1)}`$ for all $`p\in\mathcal M`$, and that there is a fixed $`\xi>0`$ with

```math
E(V)=\#\{u,v,w,z\in V:u+v=w+z\}\le N^{3-\xi}.
```

Then for some fixed $`\eta>0`$ one has $`\int_S H_P\ll N^{-\eta} P/N`$.

See [the harmonic tests](tests.md), and for the square bound [the level summation in (6)](projection.md#2-the-least-scale). The [comparison of angle resolutions](assignment.md) lets us verify the assignment condition using another list.

## 3. Weighted triples

Take three lists $`V_i`$ of at most $`N`$ distinct positive integers apiece. Each record $`(x,a)`$ uses one label $`x_i`$ from each list and a primitive integer relation

```math
\sum_i a_i x_i=0,\qquad a_1>0,\qquad a_i\ne0.
```

Write

```math
G=\gcd(x_1,x_2,x_3),\qquad D=\max_i x_i/G,\qquad
u_i=\gcd(x_j,x_k)/G\quad(\{i,j,k\}=\{1,2,3\}).
```

Require uniformly

```math
[a_i]=\alpha,\qquad [D]=\mu,\qquad u_i\lesssim1,\qquad
0<\alpha<1/2,\quad\mu>1+\alpha.
```

Give records nonnegative weights with

```math
\sum_{x_i,a:\ d\mid a_i} w(x,a)\lesssim 1/d
```

at every pair of fixed labels in the other positions, for each $`i`$ and positive integer $`d`$.

**Theorem 4.** Fix $`I\subset\{1,2,3\}`$ nonempty, and suppose $`P^+(a_i)\lesssim1`$ for every $`i\in I`$, uniformly on records. If the total weight is $`\gtrsim N^2`$, on a subsequence there is a restriction of weight $`\gtrsim N^2`$ on which the participating labels $`U_i`$ satisfy

```math
|U_i|\gtrsim N,\qquad |U_i-U_i|\lesssim N
  \quad(i\in I).
```

In particular the total weight is eventually at most $`N^{2-\eta}`$ for some fixed $`\eta>0`$ in either case below.

* All three positions belong to $`I`$.
* For some $`i\in I`$ there is a fixed $`\xi>0`$ with $`E(V_i)\le N^{3-\xi}`$.

In these power savings one may replace every subpower allowance, including on $`P^+(a_i)`$, by a common sufficiently small fixed power $`N^\eta`$. More precisely, fix $`\alpha,\mu`$, the polynomial bound on labels and, in the second case, $`\xi`$. Allow a factor $`N^\eta`$ on either side of the target sizes $`N^\alpha,N^\mu`$ and in each subpower upper bound. The weight is at most $`N^{2-\eta}`$ for all sufficiently large $`N`$, for some $`\eta>0`$. Otherwise a diagonal sequence with $`\eta\downarrow0`$ violates the asymptotic version.

## 4. Proof for weighted triples

Suppose the weight is $`\gtrsim N^2`$. Apply [the preparation of the lists](../power-heights/reduction.md), using the same steps as in [the proof above the linear threshold](../relative-heights/README.md#2-proof). The two largest labels are comparable up to subpowers by the relation and the common exponent of its coefficients. Fix $`G`$, divide all labels by it, impose the coefficient gcds in (4) and the cross gcds in (5) of that preparation, and dyadically restrict labels and coefficients.

After pruning low incident weights the lists are in $`(Y_i/2,Y_i]`$, with two $`[Y_i]=\mu`$ and all $`[Y_i]>1`$. None contains $`\gtrsim N`$ labels on a translated arithmetic progression of length $`\lesssim N`$, even on a subsequence. Indeed the cited progression exclusion uses only $`\mu>1+\alpha`$ in its exponent comparison. The coefficient ranges are $`M_i/2<|a_i|\le M_i`$. All restrictions retain weight $`\gtrsim N^2`$.

No list in a position in $`I`$ now admits an energy saving by a fixed power. Suppose it did, calling this position one. Apply [the deletion of highly populated progressions](../relative-heights/centers.md#1-deleting-highly-populated-progressions) to the other two lists, obtaining [(4) here](projection.md) while retaining the weight to within subpowers. We can now apply [the restricted trilinear estimate (7)](mixed.md) with $`b_v=c_m=1`$, taking for $`\mathcal M`$ the set of signed first coefficients on the remaining records. Direct expansion gives

```math
\int G_1^* G_2 G_3\gtrsim M/N,
  \qquad M=\max_i M_i.
```

Indeed all terms are nonnegative after integration. Each retained record contributes at least $`N^{-3}`$ and has weight $`\lesssim1/M`$ by taking $`d=|a_1|`$ in the opposite bound. This contradicts (7) and proves the exclusion of energy saving. The deletion was used only to derive this contradiction.

Apply [the extraction by large energy](../power-heights/reduction.md#2-crossing-between-positions), restricting in one designated position at a time and pruning again after each restriction. The hypotheses for excluding energy saving persist. This gives the stated $`U_i`$ after restoring the common factor.

If all positions were designated, apply [the theorem at many denominators](../denominators/README.md#1-statement) **before** restoring $`G`$, with $`\beta=(\mu-1)/\alpha>1`$. It excludes these small difference sets at retained weight $`\gtrsim N^2`$. If any designated list had a fixed power saving in additive energy, this is already impossible by $`E(V_i)\ge |U_i|^4/|U_i-U_i|`$. Both conclusions follow.

## 5. Actual scores

Use [the actual shorter records](../dense-completion/README.md#4-actual-scores) and put $`H=\max_i |a_i|`$. For each fixed $`\epsilon>0`$ there is $`\eta>0`$ such that the weight on

```math
H\le N^{1/2-\epsilon},\qquad
D\ge N^{1+\epsilon}H,\qquad
\max_i P^+(a_i)\le N^\eta
```

is $`o(N^2)`$. This also holds with the prime restriction in just one position if its list has a fixed power saving in energy, allowing $`\eta`$ to depend on this saving.

Indeed pass to the same positive lower bound on $`[H]`$ and the same opposite divisor bounds as in the cited proof. If no fixed $`\eta`$ sufficed, choose $`\eta\downarrow0`$ and arbitrarily late instances so that the weight is $`\gtrsim N^2`$. Dyadic restriction and compactness give limiting exponents $`0<\alpha\le1/2-\epsilon`$ and $`\mu\ge1+\epsilon+\alpha`$. This contradicts Theorem 4.

These results leave open larger prime factors and the linear threshold. They do not settle the general single-grid question or the exact Lonely Runner conjecture.

## 6. Checks

Run [the exact checks](check.py) on Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The two-factor split is checked on 19,999 integers and the divisor choice on 267,247 dyadic targets. In the projected hit calculation the set retained after deleting one center changes for 1,892 of 2,430 preimages. The script checks 7,408 distinct projected pairs, including pairs coming from several divisors, and the weighted change of variables at 1,407 test parameters. These are finite checks of the identities and inequalities used in the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
