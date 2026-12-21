# Unequal degrees

[Main results and proof index](README.md)

Use (5)–(6) of [the initial ranges](groups.md#1-initial-ranges) with $`1/4\le t\le\beta`$. We have $`\sigma\le\beta-t<.065`$ and $`R P/Y\asymp_*P^{\beta-2t}\lesssim1`$.

## 1. Reaching the common setting

Use [Finer Rows, Graphs §§1–3](../finer-rows/graphs.md). Its proof uses $`\sigma\le\beta-t`$ and $`\beta<1/3`$ with no smaller upper bound needed. In particular the two alternatives in the proof of (FR 8) still give $`E\le\beta-t`$ since $`\sigma/2\le\beta-t`$. At the system choice impose also the weight bound of [Paired Lattices, Projection §2](../paired-lattices/projection.md#2-selection-across-systems) by simultaneous averaging as in [its system selection](../paired-lattices/ranges.md#3-selecting-a-system-and-taking-the-limit). We keep a fixed $`\alpha`$ throughout. The original power exclusion (FR 3) applies at $`t\ge1/4`$ and gives the exclusion at (FR 13).

In the notation of (FR 7)–(FR 14), the right degree exponents of the graphs $`A,U`$ are

```math
\theta=1+\sigma,\qquad
\rho=t-\sigma+c+D,\quad c\ge t+\sigma,\quad
D,e\ge0,\quad d=D-e\ge-\sigma.
```

At the left of $`U`$ the count and degree exponents $`r,l`$ satisfy

```math
r+l=k-\sigma+\psi,\qquad \psi=c-t+e\ge0,
  \qquad 1-\beta-\sigma\le l\le1-t.
\tag{9}
```

If $`d\ge1+\sigma-2t`$, [Paired Lattices, Ranges §2](../paired-lattices/ranges.md#2-few-right-vertices) gives a contradiction. Indeed $`g\ge5-3\beta-k>\max(0,3+\beta-k)`$, the upper exponent for $`W^2/T`$ is now at most $`7\beta_0-2<.20`$, and $`W/X`$ still saves a power by $`W\lesssim P^{k-1+3\beta}`$. Thus one may assign the rational values first and then repeat the rank-two count on the retained graph with just one approximant per endpoint. The comparison with (FR 9) needs only $`-1+3\beta<0`$.

For $`d<1+\sigma-2t`$ use [Counts §2](../finer-rows/counts.md#2-mixed-four-step-paths) up to the final pairing lemma. The left count and degree exponents $`s,j`$ in $`A`$ satisfy

```math
s\le k,\qquad s+j=k-2t-d+\theta,\qquad j>0,\qquad
J=j+\rho=1+k-s+\psi.
\tag{10}
```

The four-step count has $`g=2(l+\theta)-s\ge4-2\beta-k>\max(0,3+\beta-k)`$ and

```math
W^2/T\lesssim P^{k-3+5\beta}\lesssim P^{1+\omega}.
```

As in [the high degree case](high.md#1-reaching-the-common-setting), $`1+\omega<2`$ suffices. A single candidate matching $`\gtrsim P^J`$ legs at each of $`\gtrsim P^s`$ middle vertices would give (FR 13) at $`\gtrsim P`$ labels at one right vertex, since $`\theta=1+\sigma`$ and the fixed-label bound there in $`A`$ is $`\lesssim P^\sigma`$.

Thus we reach [the common setting](groups.md#2-the-common-candidate-problem) and obtain groups with exponent $`a`$ in (7). In particular

```math
\psi\le k-s+\psi<a\le j.
```

By (10) and $`\sigma\le\min(2t-1/2,\beta-t)`$ this gives

```math
\psi<1-2t+2\sigma\le (1+2\beta)/3<19/35.
\tag{11}
```

## 2. The finer graph

Write $`z\in[-(p-1),0]`$ for the residue in a group. Each leg in it gives

```math
w=(u-z)/p,\qquad pI'=I-J_p-qz,\qquad
q w-u_*=I'+O(P^{o(1)}/T).
\tag{12}
```

In the weight bound imposed in §1, the weight of a leg counts the primes taking the projected cell of $`r_1r_2 w`$ into the original chosen bins up to the stated slack. Here $`r_1,r_2`$ are the two primes of the system. This weight is constant in the group. The sum over all legs is

```math
\lesssim R P^{1+2c+e}
\asymp_* P^{s+J+c-t}
```

by (10). Our groups carry $`\gtrsim P^{s+J}`$ legs. Thus we can impose a weight cutoff $`\lesssim P^{c-t}`$ while keeping this count, by taking a sufficiently large subpower factor.

Take cells of scale $`1/(P T)`$ for $`w`$. Each occupied cell now has $`\lesssim P^{c-t}`$ groups. Indeed a surviving group counts the prime $`p`$ of each other group in that cell in its weight, by [the slack choice](../paired-lattices/projection.md#2-selection-across-systems). For fixed $`p`$, the cell specifies $`u`$ to within $`\lesssim1/T`$ modulo one, giving subpower choices of $`u,z`$. Select a dyadic group count per cell, say $`\asymp_*P^\Delta`$ with $`\Delta\le c-t\le\psi`$, retaining the leg count.

Use the graph $`Q`$ joining cells to old endpoints $`u_*`$ by (12). Substitute the cell center for $`w`$. Merge equal occurrences of a cell, label $`q`$ and endpoint, as in [Finer Rows, Lifting §§1–2](../finer-rows/lift.md#1-the-finer-rows). We give the bounds with the two different original degrees. At a cell and label there are subpower choices of endpoint by (12) and the local count at scale $`T`$. At a given endpoint and label with branch $`I'`$ there are subpower choices of cell. At a cell and label before merging there are $`\lesssim P^\Delta`$ edges, since a group fixes $`u,p,z`$ and $`q`$ then specifies the first edge up to subpowers and hence fixes $`J_p\bmod p`$. At an endpoint before merging there are $`\lesssim P^{l+\theta}`$ edges, and $`\lesssim P^{l+\sigma}`$ with label $`q`$ prescribed, by choosing the unrestricted old edge and then the selected one.

Keep a dyadic multiplicity band of exponent $`b\le\Delta`$ preserving the exponent before merging. Thus $`Q`$ has $`\asymp_*P^{s+J-b}`$ merged edges, with left and right degree upper exponents

```math
A=a+\Delta-b>0,\qquad B=l+\theta-b.
```

The count upper exponents at the two sides are $`s+J-a-\Delta`$ and $`r`$. Both degree bounds are attained on average since $`r+l+\theta=s+J`$. Prune low degrees on both sides, keeping the vertex and edge count exponents and attaining degree exponents $`A,B`$ at each remaining vertex. This uses successively deleting below sufficiently small subpower fractions of the two degree bounds. At fixed right vertex and label the multiplicity is $`\lesssim P^{l+\sigma-b}=P^{B-1+o(1)}`$.

## 3. Reverse paths with several candidates

Use the [reverse four-step argument](../paired-lattices/reverse.md#1-path-records) starting and ending at vertices of type $`u_*`$. At each middle vertex of that type there are $`\asymp_*L`$ legs and $`\asymp_*L^2`$ paths with four distinct primes, $`L=P^{A+B}`$. The counting proof there applies since each fixed label saves a power on either side. The rank exponent is

```math
\begin{aligned}
  g'&=2(A+B)-r>2(l+\theta)-r\\
  &\ge 5-3\beta-k-\psi,
\end{aligned}
```

using $`a>\psi\ge\Delta\ge b`$ and (9). Thus $`g'>\max(0,3+\beta-k)`$ by (5), (11). Since $`P^4/T`$ saves a power, the rank and approximation argument through (7) of that chapter applies with

```math
\begin{aligned}
  W'&\lesssim P^{4-g'},\\
  (W')^2/T&\lesssim P^{5-k+\beta-2g'}
    \lesssim P^{k-5+7\beta+2\psi}\lesssim P^{1.29}.
\end{aligned}
```

The final exponent uses $`7\beta_0-2+38/35<1.29`$.

The [exceptional leg argument](../paired-lattices/reverse.md#2-a-rational-at-an-old-endpoint) applies unchanged up to its last uniqueness test at one fixed leg. Indeed the first two uniqueness tests cost $`(W')^2/(P^2T)=o(1)`$, and the paths with both exceptions number $`\lesssim P^r P^B L`$, negligible by $`A>0`$. If a full count has one exception, a single candidate already matches $`\gtrsim L`$ legs at some $`u_*`$. Otherwise at some $`u_*`$ we have $`\gtrsim L^2`$ paths each with a reduced candidate $`x=n/d`$ satisfying

```math
1\le d\lesssim W',\quad |n-d u_*|\lesssim W'/T,\qquad
x\equiv-I'\bmod q
```

at the first edge of each leg, with the respective branch and label and a unit denominator.

For a fixed leg there are $`\lesssim P^{.29}`$ candidates by the index-$`q`$ lattice count. Two distinct candidates match at most $`\lesssim P^A`$ legs in common, since their nonzero cross determinant gives subpower choices of $`q`$, then the residue gives subpower choices of the edge, and the cell has $`\lesssim P^A`$ continuations. More explicitly, take a dyadic band of $`M`$ candidates each matching $`\asymp_*D_1`$ legs with $`M D_1^2\gtrsim L^2`$. We have

```math
M D_1\lesssim L P^{.29},\qquad
(M D_1)^2\lesssim L(M D_1+M^2 P^A)
```

by summing incidences and applying Cauchy on legs. If $`D_1`$ saves a power against $`L`$, the first term in parentheses is negligible and $`L P^{-.29}\lesssim D_1\lesssim (LP^A)^{1/2}`$, giving $`B\le.58`$. This contradicts

```math
B\ge2-\beta-\psi>1
```

by (11). Passing to subsequences for the degree exponents, we therefore have one candidate matching $`\gtrsim L`$ legs.

At this one $`u_*`$ there are $`\gtrsim P^B`$ matching merged edges. Restore all copies to get $`\gtrsim P^{l+\theta}`$ original legs. As in [the reverse return](../paired-lattices/reverse.md#3-returning-to-the-original-exclusion), fix one of $`\lesssim P^l`$ original unrestricted edges with data $`p,v,J_p`$, keeping $`\gtrsim P^\theta`$ legs. By (12) these have

```math
p x-J_p\equiv-p I'-J_p\equiv-I\bmod q.
```

The rational has height below $`P^{900}`$. Since a leg is specified by its two old edges and the selected multiplicity at a prescribed right vertex and label is $`\lesssim P^\sigma`$, we get $`\gtrsim P^{\theta-\sigma}=P^{1+o(1)}`$ distinct labels. This contradicts (FR 13) and finishes the graph proof.
