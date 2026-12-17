# Finding a set with small additive growth

[Main results and proof index](README.md)

## 6. Reducing to one scale

Give each center $`u_I`$ mass $`\nu(u_I)=m_I/n`$, so $`\nu`$ is a probability measure. Say that a set of centers is captured if its elements have representations as in (1), with centers in place of speeds and the specified rank and height bounds. To return to speeds substitute one speed from each anchor class and divide by the label of the represented speed. By §2 every label has height at most $`e^4 n^4\le n^8`$. Clearing the denominators of the $`r`$ anchor labels and the inverse of the represented label increases the exponent by at most $`8(r+1)`$. In the case with $`r`$ depending on $`\delta`$ we will use anchor labels with a common denominator to retain an absolute height exponent. Fixed factors in rank and mass bounds can be absorbed by increasing $`C_*`$ since $`\delta\le1/6`$.

Choose $`x`$ on each edge to be a position attaining the maximum in $`L`$. When $`x`$ is not the distinguished position, take that distinguished position as $`z`$. Otherwise take either remaining position as $`z`$. Use the third position for $`y`$. Keep just one fixed permutation of the three roles, the one of largest total weight. There were at most six choices, so this retains mass at least $`\delta/2`$ when giving each edge mass $`w/n^2`$. Henceforth $`x,z`$ is always a capped pair. Use the full loads from §2, before this selection.

Here $`x,y,z`$ also denote the corresponding centers. Distinct positions are treated as separate copies even if some centers coincide. The marginal in each position is bounded by $`\nu`$ and the marginal at a capped pair by $`\nu\times\nu`$. Indeed each ordered pair of actual speeds in these positions contributes at most $`1/n^2`$ in the full family. Write

```math
x=\alpha y+\gamma z,\qquad \alpha\gamma\ne0,\qquad
\alpha/\gamma=\beta_x, \tag{21}
```

ordering the other two positions in (5) accordingly. The heights of $`\alpha,\gamma`$ occur among the heights in (6). For fixed $`y,z`$ and ratio $`\alpha/\gamma`$, the mass of the edges with $`e^L\ge K`$ and these data is at most $`\nu(y)\nu(z)/K`$. Indeed a single such edge has $`p_x\le 1/K`$ for these data because of our orientation. The full-family load then bounds the whole group. We keep the individual labels when applying Lemma 2 and may aggregate equal center relations by adding their masses for the graph arguments.

We have total mass at least $`\delta/2`$ and $`e^L\le n^{M_0+2}`$ by §1. Use the least dyadic $`K_0\ge (C_{\mathrm{cut}}/\delta)^{4000}`$ with $`C_{\mathrm{cut}}`$ a sufficiently large constant. The lower bounds required of $`K_0`$ in the argument for $`K\ge K_0`$ depend only on $`A_0`$, apart from explicit inequalities involving $`\delta`$ in §§6 and 9. The constants from the case $`e^L<K_0`$ are never used to choose $`C_{\mathrm{cut}}`$.

In a family of mass $`t`$ with the three $`m`$'s within a factor $`R`$ of one another on each edge, put the sizes in bins $`[2^s,2^{s+1})`$. The bin indices on an edge differ by at most $`J=\lceil\log_2 R\rceil+1`$. Let $`b_s`$ be the total $`\nu`$-mass in bin $`s`$. The mass of edges with the first size in a bin of mass less than $`\tau`$ is at most

```math
\sum_{s:\ b_s<\tau} b_s\sum_{|j-s|\le J}b_j
  \le (2J+1)\tau. \tag{22}
```

Use a capped pair containing that first position to sum over its partner. The other positions have the same bound. Choosing $`\tau=t/(6(2J+1))`$ leaves at least half the mass on at most $`\tau^{-3}`$ triples of bins. Within each position on a fixed triple of bins, all centers have comparable mass within a factor two.

**The part below the cutoff.** Suppose the mass with $`e^L<K_0`$ is at least $`\delta/8`$. Until the start of the part above the cutoff, permute the names in (21) if needed, solving the relation so that $`y,z`$ is a capped pair. All coefficient heights still occur in (6). Here $`D\le\log(8/\delta)`$ and $`L\le\log K_0=O(\log(1/\delta))`$. By (6), (19) and Markov's inequality retain half the mass with

```math
H(\alpha), H(\gamma), m_i/h, h/m_i,\quad
d_y, b_y/m_y, m_y/b_y\le\delta^{-O(1)}
```

at every position $`i`$, writing $`\lambda_{v_y}=b_y/d_y`$ in lowest terms. Apply (22), then fix a single coefficient pair in (21) and a single denominator $`d_y=D_0`$. There are at most $`\delta^{-O(1)}`$ choices of bins, coefficients and denominator after the restrictions, so some choice has mass at least $`\delta^{O(1)}`$.

Write $`X,Y,Z`$ for the three sets of participating centers and $`M=\max(|X|,|Y|,|Z|)`$. Each set has $`\nu`$-mass at least the edge mass by the individual marginal bounds. By the chosen bins and size ratios, every participating center has mass between $`\delta^{O(1)}/M`$ and $`\delta^{-O(1)}/M`$. The cap on the input pair thus gives at least $`\delta^{O(1)}M^2`$ distinct pairs $`y,z`$ with $`\alpha y+\gamma z\in X`$. The graph argument in §7 gives $`A\subseteq Y`$ of size at least $`\delta^{O(1)}M`$ with $`|A-A|\le\delta^{-O(1)}|A|`$, hence $`|A+A|\le\delta^{-O(1)}|A|`$ by the same section.

Here is a direct way to get an absolute exponent for the heights. Put $`k=\lceil\log_2 n\rceil`$. Choose a maximal subset $`P\subseteq A`$ with no nonzero integral relation on its centers of maximum coefficient at most $`2^k`$. Every member of $`A`$ has a representation in $`P`$ with coefficients and denominator at most $`2^k`$. Furthermore all $`|P|^k`$ sums $`\sum_{j=0}^{k-1}2^j p_j`$ with $`p_j\in P`$ are distinct. Indeed a collision would either give a forbidden relation or give identical binary expansions for each coefficient. The covering argument at the end of §7 with base two gives

```math
|P|^k\le |A|\delta^{-O(k)},\qquad
|P|\le \delta^{-O(1)}.
```

For each anchor $`p\in P`$ choose a participating speed $`v_p`$ with $`D_0p=b_pv_p`$. Then $`D_0,b_p\le n^8`$ by §2, and the same denominator $`D_0`$ suffices for all anchors. Substituting the speed anchors and dividing by the label of any speed in a represented class costs at most a factor $`n^{16}`$ in height. Since $`2^k\le 2n`$ and $`\nu(A)\ge\delta^{O(1)}`$, the conclusion follows in this case with an absolute exponent.

**The part above the cutoff.** Otherwise discard the mass with $`e^L<K_0`$. Put $`d=\delta/32`$. Process dyadic shells $`K\le e^L<2K`$ in increasing order from $`K_0`$. Before testing a shell, repeatedly prune a center in any of the three positions whose remaining edge mass at that position is less than $`d`$ times its $`\nu`$-mass. Delete that copy and its incident edges. These prunings over the entire process cost at most $`3d`$. Stop at the first shell with surviving mass at least $`K^{-a}`$, where $`a=1/1000`$. Otherwise discard this shell and continue. All discarded shells together cost at most

```math
\frac{K_0^{-a}}{1-2^{-a}}<\delta/8.
```

Thus a stopping shell exists. Keep the full surviving family, including higher shells, for §9. Every surviving $`x,y,z`$ has degree at least $`d`$ times its mass there and the load per slope over $`y,z`$ is at most $`\nu(y)\nu(z)/K`$.

Inside the stopping shell apply (6) and Markov's inequality. Keeping at least half the mass ensures

```math
H(\alpha),H(\gamma),m_i/m_j\le K^{C_0} \tag{23}
```

for every pair of positions and some absolute $`C_0\ge1`$, since $`D\le a\log K`$ and $`L\le\log(2K)`$. By (22) a single triple of bins retains mass at least $`K^{-8a}`$ for large $`K`$. Indeed $`J=O(\log K)`$, so the lower bound $`t\tau^3/2`$ suffices. Within these bins prune all three positions, this time at degree $`K^{-1/20}\nu`$. This costs at most $`3K^{-1/20}`$. Denote the resulting family by $`\mathcal F`$ and its mass by $`t_0`$. It has

```math
\begin{gathered}
t_0\ge K^{-1/20},\qquad
d_u\ge K^{-1/20}\nu(u)\quad\text{in each position},\\
\sum_{\mathcal F:\ y,z,\ \alpha/\gamma=s}\! w/n^2
  \le K^{-1}\nu(y)\nu(z)\quad\text{for every }s.
\end{gathered} \tag{24}
```

In §§6–9 the symbols $`d_x,d_y,d_z`$ for the case above the cutoff denote incident masses in $`\mathcal F`$, distinguished by position. Take $`X,Y,Z`$ to be the participating centers here and $`M`$ the largest of their cardinalities. Each has mass at least $`t_0`$ by the individual marginal bounds. Within the largest position by cardinality, the masses are between $`t_0/(2M)`$ and $`2/M`$. The bins and (23) show that every retained center in all three positions has mass at least $`K^{-O(1)}/M`$ and at most $`K^{O(1)}/M`$. The constants in these powers and in §7 are fixed before choosing any path length.

There is also a weaker estimate for *every* pair $`u,v`$ of positions in $`\mathcal F`$. Write $`f(u,v)`$ for the joint mass at specified centers. Then

```math
f(u,v)\le K^{C_2}\nu(u)\nu(v),\qquad C_2=5C_0+2. \tag{24a}
```

Indeed if the pair is uncapped, fixing $`\alpha,\gamma`$ determines the third center $`w_*`$ and the pair $`u,w_*`$ is capped. Its mass is at most $`\nu(u)\nu(w_*)\le K^{C_0}\nu(u)\nu(v)`$ by (23). There are at most $`4K^{4C_0}`$ possible coefficient pairs. This argument estimates the total over all labels mapping to each coefficient pair. We will only use (24a) in this one family $`\mathcal F`$.

## 7. A large dilate

Here and below $`A+B`$ denotes a sum of sets and $`t\cdot A`$ a scalar dilate. We recall three elementary additive facts.

1. $`|U-W|\le |U-V||V-W|/|V|`$ for finite nonempty sets. Choose one representation of each difference in $`U-W`$ and insert each element of $`V`$ in the middle. The resulting pairs of differences are distinct.
2. $`V`$ is covered by at most $`|U+V|/|U|`$ translates of $`U-U`$, by taking a maximal disjoint subfamily of translates $`U+v`$.
3. If $`|A-A|\le B|A|`$, the sum of $`r`$ copies of $`A`$ and $`s`$ copies of $`-A`$ has size at most $`B^{r+s}|A|`$. For a proof choose a nonempty $`T\subseteq A`$ minimizing $`b=|T-A|/|T|`$. Then $`|T+C-A|\le b|T+C|`$ for every finite nonempty $`C`$. Add the translates $`T+c`$ one by one. If a subset $`T'+c`$ of the new translate is already covered, with $`T'`$ taken as large as possible, then $`T'+c-A`$ is already covered on the sum side, so the increase there is at most $`b(|T|-|T'|)`$ by minimality, using $`|T'-A|\ge b|T'|`$ also for the empty set. Iterate with $`C`$ a sum of copies of $`-A`$ and apply fact 1 with $`T`$ in the middle.

**Graph argument.** Suppose $`Y,Z`$ have sizes at most $`M`$, and $`G\subseteq Y\times Z`$ has at least $`\eta M^2`$ edges for $`0<\eta\le1`$. Suppose also the values $`y+s z`$ on its edges belong to a set of size at most $`M`$, for a fixed nonzero $`s`$. There exist $`A\subseteq Y,B\subseteq Z`$ with

```math
|G\cap(A\times B)|\gg \eta^{O(1)}M^2,\qquad
|A-A|,|B-B|\ll \eta^{-O(1)}M. \tag{25}
```

To prove this prune $`Y`$ to degrees at least $`\eta M/2`$, retaining at least $`\eta M^2/2`$ edges. Call an ordered pair of remaining $`Y`$-vertices bad if it has fewer than $`\eta^3M/10000`$ common neighbors. Add isolated $`Z`$-vertices up to $`M`$ and take the neighborhood $`A_0`$ of a uniformly chosen $`Z`$-vertex. Its expected size is at least $`\eta M/2`$ and the expected number of ordered bad pairs inside it is at most $`\eta^3M^2/10000`$. The chance of size at least $`\eta M/4`$ is at least $`\eta/4`$. Markov bounds the probability of exceeding the next bad-pair threshold by $`\eta/10`$. Hence we can take this size with at most $`\eta^2M^2/1000`$ bad pairs. Drop vertices with more than $`|A_0|/4`$ bad partners inside $`A_0`$, retaining $`A`$ of size at least $`|A_0|/2`$.

For every $`y,y'\in A`$ there are at least $`|A_0|/2`$ intermediate vertices $`u\in A_0`$ good with both. Taking independent common neighbors $`z,z'`$ gives $`\gg\eta^{O(1)}M^3`$ representations

```math
y-y'=(y+sz)-(u+sz)+(u+sz')-(y'+sz').
```

For a fixed endpoint pair the four entries recover $`z,u,z'`$, proving the first difference bound. Let $`B`$ consist of vertices with at least $`\eta|A|/4`$ neighbors in $`A`$. They retain at least $`\eta|A| M/4`$ edges. For every $`z,z'\in B`$ choose neighbors $`y,y'\in A`$. There are $`\gg\eta^{O(1)}M^2`$ distinct representations

```math
s(z-z')=(y+sz)-(y-y')-(y'+sz')
```

for fixed endpoints. Counting them gives the second difference bound. This proves (25).

**Applying the graph argument.** For a pair $`y,z`$ let $`f(y,z)`$ denote its incident mass in $`\mathcal F`$. The pairs with $`f(y,z)\ge(t_0/2)\nu(y)\nu(z)`$ carry at least $`t_0/2`$ total mass. Each such pair admits at least $`K t_0/2`$ distinct slopes $`s=\alpha/\gamma`$ by (24). There are at least $`M^2/K^{O(1)}`$ such pairs by (24a) and the upper bound on a center mass. From (23) there are at most $`K^{O(1)}`$ different coefficient pairs. Thus one coefficient pair occurs over a graph $`G`$ of at least $`M^2/K^{O(1)}`$ of these good pairs. On that graph $`y+(\gamma/\alpha)z\in (1/\alpha)\cdot X`$. Apply (25), obtaining $`A\subseteq Y,B\subseteq Z`$, each of size at least $`M/K^{O(1)}`$, with both difference sets of size at most $`M K^{O(1)}`$ and with at least $`M^2/K^{O(1)}`$ good pairs in $`A\times B`$.

Each of these good pairs still has its original choices in $`\mathcal F`$. There are at least $`K^{4/5}`$ distinct ratios $`s=\gamma/\alpha`$ for each of which a single coefficient pair gives at least $`M^2/K^{O(1)}`$ incidences inside $`A\times B`$. To check this, count an incidence once for each pair $`y,z`$ and each distinct coefficient pair $`(\alpha,\gamma)`$ present, regardless of how many original labels induce it. Discard labels with fewer incidences than the number of good pairs there divided by twice the number of possible labels. The total number of discarded incidences is less than the number of good pairs, leaving at least one good pair with all its original ratios. The reciprocation from (24) preserves distinctness.

For each retained $`s`$,

```math
|A+s\cdot B|\le M K^{O(1)}. \tag{26}
```

Indeed for fixed $`a\in A,b\in B`$ each incidence $`a',b'`$ for the selected coefficient pair gives a distinct representation

```math
a+sb=(a-a')+(a'+sb')+s(b-b').
```

The middle entry runs over at most $`M`$ values. Use (25) and divide the count by the lower bound on the incidences.

Fix one retained $`s_0`$. By fact 1 with $`-s\cdot B`$ in the middle,

```math
|A-t\cdot A|\le M K^{O(1)},\qquad t=s/s_0.
```

The same type of bound holds for a nonzero difference of two such multipliers. Indeed each of their dilates is covered by $`K^{O(1)}`$ translates of $`A-A`$ by fact 2, using $`-A`$ in place of $`U`$. Apply fact 3 to bound the sum with these two dilates. Inversion preserves the bound by rescaling, and multiplication of two multipliers preserves it with polynomial losses by fact 1. All these multipliers before taking powers have rational heights at most $`K^{O(1)}`$ by (23).

Either some $`|t|\ge K^{1/4}`$, or two of the $`K^{4/5}`$ distinct numbers have distance at most $`K^{-1/4}`$ for large $`K`$. In the latter case invert their difference. Taking a fixed positive power, we obtain a rational $`\lambda`$ with

```math
|\lambda|\ge K^{20(C_0+1)},\qquad H(\lambda)\le K^{O(1)},\qquad
|A-\lambda\cdot A|\le K^{O(1)}|A|. \tag{27}
```

We will need a bound uniform in the number $`k`$ of summands. Put $`U=A-A`$. By facts 2 and 3, $`U+\lambda\cdot U`$ is covered by $`K^{O(1)}`$ translates of $`U`$. Indeed cover $`\lambda\cdot A`$ first by translates of $`U`$, then cover the sum of three copies of $`U`$ by translates of $`U`$ using $`A`$ in fact 2. In the application to §6 take $`\lambda=2`$ and replace $`K`$ by $`1/\delta`$. There $`U+2\cdot U`$ is contained directly in the sum of three copies of $`U`$. Scale the resulting cover by successive powers of $`\lambda`$, starting with the two highest powers in a sum and proceeding downwards. Since $`A`$ itself is in a translate of $`U`$, this bounds the sumset by $`|U|`$ times the number of translates to power $`k-1`$. In the present setting this gives a fixed $`C_1`$ with

```math
\left|A+\lambda\cdot A+\cdots+\lambda^{k-1}\cdot A\right|
  \le n K^{C_1 k}\quad(k\ge1). \tag{28}
```

Increase $`C_1`$ as needed so that $`H(\lambda)\le K^{C_1}`$ and $`\nu(A)\ge K^{-C_1}`$.
