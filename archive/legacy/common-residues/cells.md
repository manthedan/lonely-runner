# Residue triangles when a common divisor reaches the coefficient height

[Main results and proof index](README.md)

## 1. Statement

Use three lists $`\mathcal L_i`$ of distinct positive integers of size at most $`N^{1+o(1)}`$ apiece. Suppose

```math
0<\alpha\le1,\quad \tau=1-\alpha,\quad
H=N^\alpha,\quad T=N^\tau,\quad
\max\mathcal L_i\le N^{\beta+o(1)},\qquad \beta<\infty.
```

Let $`Q_i=N^{\alpha+o(1)}`$ be positive pairwise coprime integers. Assume $`N^{2+\alpha-o(1)}`$ ordered triples of labels carry one signed integer equation apiece

```math
Q_1 a x+Q_2 b y+Q_3 c z=0,\qquad
0<|a|,|b|,|c|\le HN^{o(1)}. \tag{1}
```

Assume $`\gcd(ax,Q_2Q_3)=N^{o(1)}`$ and its cyclic versions. All subpower bounds are uniform. This includes the saturated case of the private-divisor reduction after a common triple gcd has been divided out. If the $`Q_i`$ have pairwise subpower gcds, replace each by $`Q_i/\gcd(Q_i,\prod_{j\ne i}Q_j)`$ and move the removed factors into its labels.

**Proposition.** Choose equations uniformly among those in (1), and set

```math
U=Q_1ax,\qquad V=Q_2by,\qquad W=Q_3cz,\qquad
R=U\bmod Q_3,\quad S=U\bmod Q_2,\quad J=V\bmod Q_1.
```

The residue triple $`(R,S,J)`$ has entropy $`3\alpha+o(1)`$ in base $`N`$. The same conclusion holds on every subfamily still having $`N^{2+\alpha-o(1)}`$ edges.

When $`\alpha<1`$ there is in addition a set of $`T N^{o(1)}`$ nonzero integers $`d`$, of size at most $`N^{\beta-\alpha+o(1)}`$ in absolute value, such that for every such $`d`$ each of the three lists has at least $`N^{1+\alpha-o(1)}`$ representations

```math
h n-h' n'= Q_jQ_k d,\qquad n,n'\in\mathcal L_i,\quad
0<|h|,|h'|\le H N^{o(1)}\qquad (\{i,j,k\}=\{1,2,3\}). \tag{2}
```

We may use only products from (1) in (2). In fact the shifts will be obtained from differences of two products in a single residue cell in each of the three lists. Section 6 gives a two-function representation at every exponent, including the endpoint.

We use [entropy and mutual information](tools.md#4-entropy) in base $`N`$ and a displayed equality of entropies or exponents allows an additive $`o(1)`$. The notation $`A\simeq B`$ for positive quantities means $`A/B=N^{o(1)}`$. We use the elementary facts that a polynomially bounded integer has $`N^{o(1)}`$ divisors, and a law on $`N^{q+o(1)}`$ values has entropy at most $`q+o(1)`$. If a conditional entropy is $`o(1)`$, outside probability $`o(1)`$ the conditioned variable comes from a list of $`N^{o(1)}`$ choices specified by the conditioning data. Apply Markov's inequality to the negative log conditional probability.

## 2. A possible entropy deficiency

The residues of $`V`$ modulo $`Q_3`$ and of $`W`$ modulo $`Q_2,Q_1`$ are $`-R`$ and $`-S,-J`$ respectively. Given $`x,y,R`$, there are subpower choices of $`a,b`$ by their size and the gcd bounds, and hence of $`c,z`$ by factoring $`-U-V`$. This holds cyclically. Thus every atom of $`(x,y,R)`$ is at most $`N^{-2-\alpha+o(1)}`$. Its three components have entropies $`1,1,\alpha`$ and are independent up to $`o(1)`$ mutual information. In particular $`U`$ has entropy $`1+\alpha`$ and $`U,V`$ are conditionally independent given $`R`$ to this accuracy, since $`U`$ and $`V`$ are specified up to subpower lists by $`(x,R)`$ and $`(y,R)`$. The other two pairs give the cyclic assertions.

Put $`\mathcal C=(R,S,J)`$. Since $`S,J`$ are functions of $`U,V`$, we have $`I(S;J\mid R)=0`$ to the same accuracy, and likewise for every permutation. Consequently the three pair mutual informations coincide, say with value $`\Delta\ge0`$, and

```math
\operatorname H(\mathcal C)=3\alpha-2\Delta,\qquad
\operatorname H(R,S)=\operatorname H(R,J)=\operatorname H(S,J)=2\alpha-\Delta.
```

Indeed the chain rule gives $`I(R;S,J)=I(R;S)=I(R;J)`$ up to negligible differences. Set $`l=1-\alpha+\Delta`$. Then

```math
\operatorname H(U\mid\mathcal C)=\operatorname H(U\mid R,S)=l,\qquad
\operatorname H(U,V\mid\mathcal C)=2l \tag{3}
```

and similarly for every role or pair. Here $`I(U;J\mid R)=o(1)`$ follows from the conditional independence of $`U,V`$ given $`R`$, and $`U,V`$ determine the entire edge up to subpower choices. These calculations do not require a bound on the largest cell.

## 3. A duplicated edge

Draw the edge as before. Keeping $`U,\mathcal C`$, draw a conditionally independent second edge with products $`U,V',W'`$. Put $`P=Q_1Q_2Q_3`$ and

```math
D=(V-V')/P=(W'-W)/P.
```

The displayed ratios are integers by the matched residues. By (3), conditioned on $`\mathcal C`$, $`(V,V')`$ and $`(W,W')`$ each have entropy $`2l`$ and together have entropy $`3l`$. Their mutual information bounds the entropy of the common function $`D`$ by $`l`$. Conversely $`\operatorname H(D\mid V,\mathcal C)=l`$ since $`V'`$ is determined by $`D,V`$ and $`\operatorname H(V'\mid V,\mathcal C)=l`$. Thus

```math
\operatorname H(D\mid\mathcal C)=l,\qquad
I(D;V\mid\mathcal C)=o(1). \tag{4}
```

In addition $`I((V,V');S\mid R,J)=o(1)`$ by (3), since even without $`S`$ the two individual conditional entropies are $`l`$. Consequently $`I(D;S\mid R,J)=o(1)`$, and similarly $`I(D;R\mid S,J)=o(1)`$. From $`I(R;S\mid J)=o(1)`$ we deduce

```math
I(D;R,S\mid J)=o(1). \tag{5}
```

For example $`I(D;R\mid J)\le I(D,S;R\mid J)=o(1)`$.

When $`\alpha<1`$ the chance $`D=0`$ is $`o(1)`$. Indeed for each $`U,\mathcal C`$ the heavy conditional values of $`V`$ with probability at least $`N^{-\tau/2}`$ number at most $`N^{\tau/2}`$. There are at most $`N^{1+2\alpha+o(1)}`$ choices of $`U,\mathcal C`$ since $`U`$ determines $`R,S`$. For each choice adding $`V`$ specifies the edge up to subpower lists. Thus the total probability of heavy values is $`O(N^{-\tau/2+o(1)})`$ and the collision probability of all light values is at most $`N^{-\tau/2}`$.

At $`\alpha=1`$ we need the same assertion only under a persistent positive deficiency. Suppose the current edge set is such that every subfamily with $`N^{2+\alpha-o(1)}`$ edges has $`\Delta`$ bounded away from zero, including along subsequences. If the collision probability stays positive, choose a most probable value of $`V`$ given each $`U,\mathcal C`$. These choices retain at least that probability since the largest atom dominates the collision probability of a law. On this restricted edge family $`V`$ is determined by $`U,\mathcal C`$. Yet §§2–3 on this family give $`\operatorname H(V\mid U,\mathcal C)=l=1-\alpha+\Delta>0`$ in the limit. This proves the required assertion also at the endpoint.

## 4. The deficiency vanishes

We work under the persistent deficiency condition of §3. Such a family exists if there is a sequence with $`\Delta`$ bounded below by some fixed $`\delta>0`$. Indeed restrict to edges where $`(R,S)`$ takes one of the values of probability at least $`N^{-2\alpha+\delta/2}`$. They carry probability bounded below by the entropy bound. This support restriction to at most $`N^{2\alpha-\delta/2}`$ values persists in every further subfamily of full exponent, where the new $`\Delta`$ is therefore at least $`\delta/2-o(1)`$. Before applying §§2–3 to such a family we may also require every participating $`y`$ to have degree at least $`N^{1+\alpha-o(1)}`$ by deleting labels of degree below the current edge count divided by twice the list size.

Write $`V=Q_2 b y`$ and $`V'=Q_2 b' y'`$. Put $`g=\gcd(b,b')`$. This integer is specified up to subpower choices from $`V`$ by factoring. It is also specified up to subpower choices from $`D`$ off the negligible zero event, since

```math
g/\gcd(g,Q_1Q_3)\mid D
```

and the removed part is subpower by hypothesis. The zero event costs $`o(1)`$ entropy even with the full range of $`g`$. By (4),

```math
\operatorname H(g\mid\mathcal C)
  \le I(D;V\mid\mathcal C)+\operatorname H(g\mid D)+\operatorname H(g\mid V)=o(1).
```

Using (5) in turn yields $`\operatorname H(g\mid J)=o(1)`$.

On the other hand,

```math
\operatorname H(V,V')=2\alpha-\Delta+2l=2+\Delta.
```

At fixed $`y,y',g`$ there are subpower possibilities for the two coefficients. In fact $`(b/g,b'/g)`$ is primitive and solves

```math
(b/g)y\equiv(b'/g)y'\pmod{Q_1Q_3/\gcd(Q_1Q_3,g)}.
```

Distinct primitive directions have cross determinant a nonzero multiple of a number of size $`N^{2\alpha+o(1)}`$, by the small gcds with $`y,y'`$. In the coefficient square of radius $`N^{\alpha+o(1)}`$ this gives subpower many by slope spacing in the two charts where either coordinate dominates. Therefore $`\operatorname H(g)\ge\Delta-o(1)`$.

On this restricted law $`g`$ has exponent bounded away from zero with probability bounded below. By the small conditional entropy, and dyadic restriction followed by a subsequence, we can retain probability $`N^{-o(1)}`$ on which

```math
g=g_J,\qquad g_J=N^{\theta+o(1)}\qquad(0<\theta\le\alpha)
```

for a single selected value at each $`J`$. The original marginal on $`(J,y)`$ has atoms at most $`N^{-1-\alpha+o(1)}`$ by §2. Thus at least $`N^{1+\alpha-o(1)}`$ distinct $`(J,y)`$ admit a nonzero multiple $`b=g_J u`$ with

```math
Q_2 y g_J u\equiv J\pmod {Q_1},\qquad |u|\le N^{\alpha-\theta+o(1)}.
```

Choose one witness per pair. By Cauchy there are $`N^{2-o(1)}`$ pairs $`y_1,y_2`$ with $`N^{\alpha-o(1)}`$ shared values of $`J`$, since summing their counts of shared values gives at least $`N^{2+\alpha-o(1)}`$ and no count exceeds $`N^{\alpha+o(1)}`$.

For one such pair, cancel $`g_J Q_2`$ in the two congruences. After fixing the gcd with $`Q_1`$ (subpower choices), this gives

```math
y_1u_1\equiv y_2u_2\pmod q,\qquad q=N^{\alpha+o(1)},\quad q\mid Q_1.
```

There are at least $`N^{\alpha-\theta-o(1)}`$ distinct pairs of $`u`$'s in one such lattice, because for fixed $`u_1,u_2`$ each possible $`g_J`$ determines $`J`$, and $`g_J\le N^{\theta+o(1)}`$. Its determinant is $`N^{\alpha+o(1)}`$ by the small gcd bounds. In rank two the number of lattice points in the indicated square would be $`O(N^{2(\alpha-\theta)-\alpha+o(1)})`$ by triangulation. This is insufficient for $`\theta>0`$. Thus the solutions lie on a line with a generator of size $`N^{o(1)}`$, including when $`\theta=\alpha`$. Both generator entries are nonzero. At fixed $`y_1`$, this confines $`y_2`$ to subpower many residue classes of periods $`N^{\alpha+o(1)}`$. These periods divide $`Q_1`$, so the resulting $`y_2`$ occupy only $`N^{o(1)}`$ classes modulo $`Q_1`$.

Fix $`y_1`$ giving $`N^{1-o(1)}`$ such choices of $`y_2`$. Keep every edge with $`y`$ in that set, retaining $`N^{2+\alpha-o(1)}`$ edges by the degree bound. Restrict further to one of the subpower number of residues, still retaining the same edge exponent. Repeat this argument in all remaining orders of the three roles. The deficiency persists at each stage, so we can fix each label modulo both other moduli. For $`\beta<1+2\alpha`$ this is already impossible by coprimality and the height bound, which leave at most $`N^{\max(0,\beta-2\alpha)+o(1)}`$ choices per label.

Here is an argument for arbitrary fixed $`\beta`$. There are at most $`H N^{o(1)}`$ coefficient triples after fixing those residues. Indeed, specifying $`a`$ gives $`b,c`$ up to subpower lists, by reducing (1) modulo $`Q_3,Q_2`$ respectively. One projective direction supplies at most $`N^{2+o(1)}`$ edges, since for fixed $`x,y`$ the value of $`z`$ is determined and each label triple carries only one equation. Thus we can retain $`H N^{-o(1)}`$ distinct projective directions, and one coefficient triple for each, each carrying $`N^{2-o(1)}`$ edges. To see this, first discard triples below a slowly decreasing power times $`N^2`$ so that the edge count retains its exponent. The direction bound applies to the remaining triples.

Some pair of roles then gives $`K\ge H^{1/2-o(1)}`$ distinct coefficient ratios. Take one rich triple per such ratio, using the first two roles for notation. On the at most $`N^{2+o(1)}`$ points $`(x,y)`$ these triples give at least $`K N^{2-o(1)}`$ incidences with lines $`Q_1ax+Q_2by=-Q_3cz`$. There are at most $`K N^{1+o(1)}`$ lines, distinct for distinct slopes or distinct third labels at a fixed slope. The [Szemerédi–Trotter theorem](tools.md#1-lines-and-points) bounds the incidence count by $`N^{o(1)}(K^{2/3}N^2+N^2+K N)`$, a contradiction. This proves $`\Delta=o(1)`$.

## 5. Simultaneous shifts

Restrict to cells $`(R,S),(R,J),(S,J)`$ carrying at most $`T N^{o(1)}`$ product values each. This retains probability $`1-o(1)`$. Indeed for a fixed positive exponent increment $`\epsilon`$ there are at most $`N^{2\alpha-\epsilon+o(1)}`$ cells larger than $`TN^\epsilon`$ in any one list since the total number of products is at most $`N^{1+\alpha+o(1)}`$. Their mass tends to zero by the maximal entropy $`2\alpha-o(1)`$ from §4. Now use a slow diagonal choice.

At $`\alpha=1`$ only this pruning is needed. It suffices also for the next section. For the rest of the present section take $`\alpha<1`$.

At each residue triangle $`\mathcal C`$ make a set of triples $`(u,v,w)`$ from the retained edges, where $`u,v,w`$ denote actual values of $`U,V,W`$. Each product triple specifies the edge up to subpower factors. Thus we have $`N^{3\alpha-o(1)}`$ triangles with $`T^{2}N^{-o(1)}`$ triples each, by the total count, the bound $`N^{3\alpha+o(1)}`$ on the number of triangles and the upper bound $`T^2 N^{o(1)}`$ from cell sizes and $`u+v+w=0`$.

In each such triangle draw configurations consisting of $`u,w_0,v,v'`$ with all four indicated triples present. We require

```math
(u,v,-u-v),\quad (u,v',-u-v'),\quad
(-v-w_0,v,w_0),\quad (-v'-w_0,v',w_0).
```

There are $`T^4 N^{-o(1)}`$ configurations. Indeed for each $`v`$ the neighbor sets in the $`u`$ and $`w`$ slots have equal size. The sum of their products is at least $`T^3 N^{-o(1)}`$ by Cauchy. Grouping these incidence pairs by $`u,w_0`$ and applying Cauchy again gives the count. The diagonal $`v=v'`$ costs at most $`T^3N^{o(1)}`$ and can be discarded.

Choose a uniform configuration including its triangle. Then $`\operatorname H(\mathcal C)=3\alpha`$ and $`\operatorname H(u,w_0,v,v'\mid\mathcal C)=4\tau`$, by the size bounds. For $`D=(v-v')/P`$ we claim

```math
\operatorname H(D\mid\mathcal C)=\tau,\qquad
\operatorname H(D\mid R,S)=\operatorname H(D\mid R,J)=
  \operatorname H(D\mid S,J)=\tau. \tag{6}
```

Indeed the three pairs

```math
(v,v'),\qquad (-u-v',-u-v),\qquad (-v'-w_0,-v-w_0)
```

have the same difference $`PD`$. Given $`\mathcal C`$ each has entropy $`2\tau`$ and any two together have entropy $`3\tau`$, since their values determine three independent linear combinations of the four configuration variables. To justify the latter statement, solving for the remaining parameter costs at most $`\tau`$ in entropy, by choosing one of the four variables in its cell. In the case of the last two pairs use $`v`$. Their mutual information therefore bounds the entropy of $`D`$ by $`\tau`$. The reverse inequality follows since $`D`$ and $`v`$ determine $`v'`$. The two entries of each pair have entropy at most $`2\tau`$ given their own two residues, so forgetting the third residue cannot increase the conditional entropy of $`D`$ by more than $`o(1)`$. This proves (6).

Since $`R,S,J`$ are mutually independent up to $`o(1)`$, (6) implies $`\operatorname H(D)=\tau+o(1)`$. Explicitly each $`I(D;R\mid S,J)`$ and its cyclic variants vanish to accuracy $`o(1)`$. The same holds after forgetting either or both conditioning entries, using independence. All three product pairs now have unconditional entropy $`2\alpha+2\tau=2`$ and each determines $`D`$. Indeed each determines its own two residues and has conditional entropy $`2\tau`$.

For each shift $`d`$ let $`p_i(d)`$ count the distinct ordered product pairs in the $`i`$th list having difference $`Pd`$. We have $`p_i(d)\le N^{1+\alpha+o(1)}`$ from the number of products. But

```math
\mathbb E\log_N p_i(D)\ge 2-\tau-o(1)=1+\alpha-o(1)
```

by the conditional entropy just proved. Thus, outside probability $`o(1)`$, the three counts are all $`N^{1+\alpha+o(1)}`$. There are at least $`T N^{-o(1)}`$ such shifts by the entropy of $`D`$ and its polynomial range. Selecting that many, with a subpower adjustment if necessary, proves (2). The magnitude bound follows directly from the product sizes and $`P=N^{3\alpha+o(1)}`$.

## 6. Two residue functions with one common error set

In the setting of §1 there are integer functions $`F,G`$ on the residue classes modulo $`Q_3,Q_2`$ respectively, and a set $`\mathcal D`$ of integers with

```math
|\mathcal D|\simeq T,\qquad
|k\mathcal D|\simeq T\quad(k\ge1\text{ fixed}),
```

such that

```math
ax\in F(ax\bmod Q_3)+G(ax\bmod Q_2)+Q_2Q_3\mathcal D \tag{7}
```

for $`N^{1+\alpha-o(1)}`$ distinct pairs $`(x,a)`$ occurring in (1). The functions can be chosen of polynomial height, the error set symmetric with $`0\in\mathcal D`$, and every $`d\in\mathcal D`$ bounded by $`N^{\beta-\alpha+o(1)}`$ in absolute value. The same conclusion holds at the other two roles, with possibly different functions and error sets. Here $`k\mathcal D`$ denotes the $`k`$-fold sumset.

Use the pruned cells in §5. Fix $`J=j_0`$ carrying at least $`N^{2-o(1)}`$ distinct product triples. Form a bipartite graph of edges $`(v,w)`$ with these values, split into cells $`B_r,C_s`$ by $`R=r,S=s`$ respectively. Each side has size at most $`N^{1+o(1)}`$, and each cell has size at most $`TN^{o(1)}`$. The negative sums on the edges of $`B_r\times C_s`$ belong to a set $`A_{rs}`$ of size at most $`TN^{o(1)}`$. These are the first products in cells $`R=r,S=s`$.

Keep edges occurring in $`N^{2-o(1)}`$ four-cycles in this graph, counting oriented choices of the two other vertices. At least $`N^{2-o(1)}`$ such edges exist, by applying Cauchy twice to give $`N^{4-o(1)}`$ four-cycles and using the trivial upper bound per edge. Thus some pair $`B_{r_0}, C_{s_0}`$ contains $`T^2N^{-o(1)}`$ kept edges.

At $`\alpha=1`$ we can finish directly. Each cell has subpower size. Pick one vertex in each nonempty cell uniformly and independently. Some choice retains $`N^{2-o(1)}`$ pairs. Use the formulas at the end of the section with those chosen vertices as centers and $`\mathcal D=\{0\}`$. There are $`N^{2-o(1)}`$ distinct first products since a first product determines its cells, hence both chosen vertices.

For $`\alpha<1`$ apply the bipartite polynomial Balog–Szemerédi–Gowers bound to these kept edges. There are subsets $`B^0,C^0`$ of the two chosen cells, each of size $`\simeq T`$, with $`T^2N^{-o(1)}`$ kept edges between them and

```math
|B^0+C^0|\simeq T. \tag{8}
```

Here are details of the graph step. Call a pair in the left side bad when its common neighborhood on the right has size below $`T N^{-\epsilon}`$ for fixed small $`\epsilon>0`$. A random right vertex has an expected $`O(T^2 N^{-\epsilon+o(1)})`$ ordered bad pairs in its neighborhood. First restrict to left vertices of degree at least $`T N^{-o(1)}`$ retaining $`T^2N^{-o(1)}`$ edges, fixing the slow losses. Some right vertex has at least $`TN^{-o(1)}`$ neighbors on that restricted left side and at most $`T^2 N^{-\epsilon/2}`$ bad pairs there. Use its neighborhood and delete left vertices with more than $`TN^{-\epsilon/4}`$ bad partners, leaving $`B^0`$ of size $`\simeq T`$. Take as $`C^0`$ the right vertices with $`TN^{-o(1)}`$ neighbors in $`B^0`$, again with slow cutoff retaining $`T^2N^{-o(1)}`$ edges. For each $`b\in B^0,c\in C^0`$ there are at least $`T^2 N^{-\epsilon-o(1)}`$ three-edge paths $`b,c',b',c`$, by avoiding the bad partners of $`b`$ among neighbors of $`c`$. For fixed endpoints these paths give distinct representations

```math
b+c=(b+c')-(b'+c')+(b'+c)
```

from three copies of $`-A_{r_0s_0}`$. Hence $`|B^0+C^0|\le T N^{\epsilon+o(1)}`$. Taking $`\epsilon`$ down slowly proves (8). In particular by the [Ruzsa triangle and Plünnecke inequalities](tools.md#2-small-sumsets) the set

```math
L=(B^0-B^0)+(C^0-C^0)
```

has size $`\simeq T`$ and $`|kL|\simeq T`$ for each fixed $`k`$. For example the individual difference sets have size $`O(|B^0+C^0|^2/\min(|B^0|,|C^0|))`$. Cover $`C^0`$ by $`N^{o(1)}`$ translates of $`B^0-B^0`$ using (8), and use Plünnecke for the differences of bounded sums of $`B^0`$.

Each kept edge between $`B^0,C^0`$ gives $`N^{2-o(1)}`$ choices of an opposite edge in the original graph. An opposite edge has at most $`T^2N^{o(1)}`$ witnesses. Consequently there are $`N^{2-o(1)}`$ edges $`(v,w)`$ with $`T^2N^{-o(1)}`$ witnesses in $`B^0\times C^0`$. In particular these $`v,w`$ have $`TN^{-o(1)}`$ neighbors in $`C^0,B^0`$ respectively. Write $`B_r^*, C_s^*`$ for the endpoints of these edges in the indicated cells.

For every $`v\in B_r^*`$ and $`c'\in C^0`$,

```math
v+c'=(v+c)+(c'-c)
```

has at least $`TN^{-o(1)}`$ representations using $`-A_{r s_0}`$ and $`C^0-C^0`$, by taking neighbors $`c`$ of $`v`$. The representations are distinct as $`c`$ varies. Thus $`|B_r^*+C^0|\le TN^{o(1)}`$. The Ruzsa covering argument puts $`B_r^*`$ in at most $`N^{o(1)}`$ translates of $`C^0-C^0`$, with centers in $`B_r^*`$. Similarly $`C_s^*`$ is covered by at most $`N^{o(1)}`$ translates of $`B^0-B^0`$ with centers in that cell. Choose one center $`v_r,w_s`$ per nonempty cell independently uniformly among these choices. Some selection keeps $`N^{2-o(1)}`$ edges in the chosen translates. On those edges

```math
u\in -v_r-w_s+ L.
```

For fixed $`u`$ its two residues specify $`r,s`$, so there are at most $`TN^{o(1)}`$ edges with this $`u`$ by the cell bounds. Thus $`N^{1+\alpha-o(1)}`$ distinct first products remain.

All differences inside any one cell are multiples of $`P`$. Put $`\mathcal D=L/P`$ and take

```math
F(ax\bmod Q_3)=(-v_r+j_0)/Q_1,\qquad
G(ax\bmod Q_2)=(-w_s-j_0)/Q_1.
```

These are integers and depend only on the indicated residues since $`r,s`$ are those of $`Q_1 ax`$. Setting unused values to zero proves (7), including the size and height assertions.
