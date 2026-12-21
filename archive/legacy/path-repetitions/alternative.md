# The first four steps at high degree

[Main results and proof index](README.md)

## 1. Parameters

Use the [normalization](../active-lifts/normalize.md#1-fixed-hypotheses-first) at the point where the primes, degree bounds and selected pairs $`\Omega`$ are available. Assume

```math
1/4\le\beta\le .34,\quad 2\le k,\qquad
k+c\beta\le3+.34c\quad(c\ge1),\qquad 0\le t\le\beta/2.
```

Here $`c`$ in the inequality is a free real parameter. The notation

```math
Y\asymp_*P^{k+1-\beta},\qquad X=PY,\qquad T=PX,\qquad
K\asymp_*P^k,\qquad R\asymp_* P^{k-2t}
```

is as in [Anchor Determinants](../anchor-determinants/groups.md#1-initial-ranges). In particular the original rows at resolution $`X`$ retain the fixed power assignment bound when $`t=0`$. For $`t>0`$ we use the exclusion (3) of [Normalization §2](../active-lifts/normalize.md#2-pairs-and-classes), with its fixed power saving. All exponents in this chapter concern one sequence.

Take the [paired systems](../active-lifts/dense.md#1-paired-edges-at-full-count) with each system consisting of two distinct primes $`r,p`$. Keep $`\gtrsim RP^3`$ paired edges in total, regularizing the left and right degrees and retaining common scales as there. Write $`P^s`$ for the left count per system and $`P^j,P^\rho`$ for left and right degrees up to subpowers. The same proof gives

```math
s\le k,\qquad j\ge1-2t,\qquad
\rho\ge1-\beta+2t,\qquad J=j+\rho\ge2-\beta. \tag{A1}
```

We have used $`\beta-2t\ge0`$. All applications of spacing, fixed-label and branch bounds follow [Systems §1](../active-lifts/systems.md#1-the-vertices).

For clarity, whenever $`\gtrsim RP^3`$ of these edges can be assigned values as in [Systems (8)–(9)](../active-lifts/systems.md#2-returning-assignments-to-the-rows), at the polynomial heights used in [Finer Rows](../finer-rows/dense.md#1-systems-of-paired-rows), there is a contradiction. Use [Active Lifts, Dense §§3–4](../active-lifts/dense.md#3-class-sizes-at-the-second-bins) with large class threshold $`P^\eta`$ for $`\eta=\tfrac12+t+.05`$. We have $`\eta<\rho`$ and $`2\eta>1+t`$. Thus there are $`\lesssim P^{1+t-\eta}`$ large classes per original bin. Their pairwise intersections cost $`\lesssim R P^{2(1+t-\eta)}P^2`$ paired edges, negligible because $`2(1+t-\eta)=.90`$. The bound $`3t<1`$ disposes of system primes dividing assigned denominators. All the other arguments of those sections apply unchanged.

## 2. Excluding a single plane per pair

Use the [records of Candidates §1](../active-lifts/candidates.md#1-the-records), with both graphs equal to our one graph. Write

```math
G=2J-s\ge4-2\beta-k>0.
```

At a fixed system and two lifted endpoints $`u_1,u_2`$, any ordered four-step path with distinct labels gives an integral vector $`(A,B,C)`$ satisfying

```math
|A|,|B|\lesssim P^2,\qquad
|A u_1-B u_2-C|\lesssim P^2/T,\qquad (A,B)=1.
```

Both $`A`$ and $`B`$ are positive and the record has subpower multiplicity. Allow a linear plane through zero to be specified separately at each endpoint pair within each system. We claim that no such choices can retain
$`\gtrsim P^{s+2J}`$ paths per system on a subpower fraction of the retained systems.

Suppose otherwise. Include all integral points in the specified plane satisfying the two displayed **upper bounds**, with common subpower factors and either sign. At endpoint pairs with fewer than two independent actual records, there are only subpower many paths in the plane by coprimality. These are negligible by $`G>0`$. At remaining pairs, dyadically selecting the count in the plane gives the [rank-two conclusion](../double-angles/paths.md#2-rank-two). That proof counts only integral points in the plane after projection to the first two coordinates and requires $`P^4/T`$ to save a power, as it does here. It applies even when other points of the box are outside the plane. Thus [Candidates (11)–(12)](../active-lifts/candidates.md#1-the-records) hold with

```math
W\lesssim P^{4-G},\qquad
W^2/T\lesssim P^{5-k+\beta-2G}
  \lesssim P^{k-3+5\beta}\lesssim P^{1.70}.
```

Follow [Anchor Determinants, High §1](../anchor-determinants/high.md#1-reaching-the-common-setting) from this comparison on. The matching-candidate argument uses only the strict exponent bound $`1.70<2`$ at this stage, as in [Finer Rows, Ranges §3](../finer-rows/ranges.md#3-the-candidate-parameter). If it does not give the requisite assignments directly, apply [the two-sided selection](../anchor-determinants/groups.md#3-matching-on-both-sides) with $`\omega=.70`$. In that argument the two group exponents $`a_i`$ obey

```math
\max_i a_i\ge J-.70.
```

Indeed, if both are smaller then $`H_i=J-a_i>.70\ge\tau_i`$. The positive margins $`H_i-\tau_i`$ give $`\tau_1=\tau_2=\tau>0`$ and $`m=2\tau`$ as there. The first side now supplies $`\gtrsim P^{H_1+\tau}`$ incidences between $`\lesssim P^{2\tau}`$ primitive directions in a parallelogram of area $`\lesssim P^{1.70}`$ and $`\lesssim P^{H_1}`$ distinct prime-index sublattices. This contradicts [Clique Rows, Theorem 1](../clique-rows/README.md#1-incidences).

Use the larger group exponent $`a`$ in [the further lift](../anchor-determinants/high.md#2-a-further-lift). The chosen graph has positive left exponent since $`a\ge J-.70>0`$ and at zero cell multiplicity exponent the $`Q`$ graph wins. Both right exponents are at least $`\rho\ge.66`$. Its four-step exponent is

```math
g'\ge 2a+J-s\ge3J-1.40-s\ge4.60-3\beta-k.
```

This is at least $`.58`$ and exceeds $`2+\beta-k`$ by a fixed margin. At $`T'=P T`$ we have

```math
(W')^2/T'\lesssim P^{4-k+\beta-2g'}
  \lesssim P^{k-5.20+7\beta}\lesssim P^{.18}.
```

The second [candidate argument](../active-lifts/candidates.md#3-candidates-at-one-vertex) thus works, and [Finer Rows, Lifting §§4–5](../finer-rows/lift.md#4-choosing-the-graph-for-a-second-count) returns the required assignments. Each use of common subpower factors can be made uniform over retained systems by taking a sequence of systems with worst loss. Together these assignments give the contradiction in §1.

## 3. Controlling overlaps of endpoint labels

Write $`\mathcal L_x`$ for the original labels at $`x`$. For each original bin $`b`$ and each prime $`r`$ in the common label range let $`d_{b,r}`$ count edges $`(x,q,b)`$ with $`r\in\mathcal L_x`$, $`r\ne q`$. We claim

```math
\sum_{b,r} d_{b,r}^2
  \lesssim RP^{3+E},\qquad E=(3\beta-1)_+. \tag{A2}
```

We may keep only one edge per row and label, by choosing the original bins from a partition.

Indeed suppose the sum has exponent exceeding that of $`RP^3`$ by $`e>E`$. For the pairs of original edges at rows this time take **all** choices with $`q`$ first and $`r`$ second. Pair these choices at fixed $`b,r`$. Choices with the same first label on both sides cost
$`\lesssim P^t\sum_{b,r}d_{b,r}\lesssim RP^{2+t}`$
by the original multiplicity bound. Take the same regularization of systems as in §1. The system count, left count per system and aggregate right count have exactly the same upper bounds as before. The new aggregate edge count thus gives

```math
j\ge1-2t+e,\qquad \rho\ge1-\beta+2t+e,\qquad
G\ge4-2\beta-k+4e>3+\beta-k.
```

At every lifted endpoint pair whose integral records span three dimensions, triangulation gives $`\lesssim P^6/T`$ records. That count is negligible here by the strict inequality. Thus §2 gives assignments on a subpower fraction of the new edges. In applying §2 we use the exponent inequalities and the height bound for the resulting assignments, stopping before the contradiction via the original selected family.

Use the same restoration to original edge values as in §1 through the unique large classes at the second bins. The cost of ambiguous edges is still negligible. At each original row the number of possible values is $`\lesssim P^t`$, by the left degree $`P^j`$ and [the disjointness of their supporting labels](../active-lifts/dense.md#3-class-sizes-at-the-second-bins). Remove the system primes dividing their denominators as there at total cost $`\lesssim K P^{2+t}`$. This leaves $`\gtrsim RP^{3+e}`$ paired edges. At the first bin $`b`$, fix now a constituent pair $`((x,q,b),r)`$. Its value $`f`$ given by the assigned row value is fixed, and every partner belongs to the congruence class of $`f`$ at $`b`$ by [Systems (10)](../active-lifts/systems.md#2-returning-assignments-to-the-rows). Such a class has $`\lesssim P`$ edges by the bound at any one prime. Since there are $`\lesssim RP^2`$ constituent pairs, the total bound $`\lesssim RP^3`$ is a contradiction. This argument for (A2) needs no common-class exclusion on the reversed pairs.

Now let $`N(x,x')`$ count original four-step paths with distinct labels between the ordered original rows $`x,x'`$. For this count all edges from the original graph are allowed. With $`D(x,x')=|\mathcal L_x\cap\mathcal L_{x'}|`$,

```math
\sum_{x,x'} N(x,x')D(x,x')
  \lesssim RP^{5+E}. \tag{A3}
```

The contributions of common labels equal to one of the four path labels are bounded by four times the total number of paths. This is $`\lesssim K P^4`$ since each leg out of a row has $`\lesssim P^{1-t}P^{1+t}`$ choices. For every other common label use Cauchy at the middle row $`z`$ and use (A2),

```math
\begin{aligned}
  \sum_{z,r}\left(\sum_{(z,q,b)} d_{b,r}\right)^2
  &\lesssim P^{1-t} \sum_{z,r}\sum_{(z,q,b)} d_{b,r}^2\\
  &\lesssim P^2 \sum_{b,r} d_{b,r}^2\lesssim RP^{5+E}.
\end{aligned}
```

Here the second inequality uses the original upper degree $`P^{1+t}`$ at each bin.

## 4. A reduced family of planes

Return to the selected pairs. At each lifted endpoint pair take the set of distinct actual records there. A record belongs to at most a subpower number of paths. By §2 we may discard every endpoint pair where some linear plane through zero contains at least $`10^{-3}`$ of these records. Indeed if this removed a subpower fraction of all paths, choosing such a plane at each of the discarded pairs would contradict §2. At remaining pairs there must be three independent records. Thus the record count is $`\lesssim P^{3+\beta-k}`$ by triangulation. Removing pairs with count below a sufficiently small subpower fraction of $`P^G`$ still leaves a subpower fraction of the total path count by the bound on endpoint pairs. It follows that

```math
4-2\beta-k\le G=2J-s\le 3+\beta-k,\qquad \beta\ge1/3.
```

We now allow an outer sequence with $`\limsup\beta\le1/3`$ and $`k\le 2+(3-\beta)(3/8+o(1))`$. Fix limits of $`k,t`$ along it and use the same letters for the limits. Thus $`\beta\to1/3`$, $`2\le k\le3`$ in the limit. All assignment arguments have taken place within individual sequences. Take a diagonal sequence of sufficiently large instances so that the subpower factors are simultaneous. By (A1),

```math
s\to k,\qquad j\to1-2t,\qquad \rho\to 2/3+2t,\qquad
G\to g=10/3-k.
```

The aggregate edge count $`\gtrsim RP^3`$ therefore requires $`\gtrsim P^2`$ systems. Every surviving endpoint pair now carries $`\asymp_*P^g`$ distinct records, so there are $`\asymp_*P^{2k+2}`$ such pairs counting their system labels.

For a pair in system $`(r,p)`$ write $`u_1,u_2`$ for its lifted endpoints and $`x,x'`$ for the corresponding original rows in the first position. There are integers $`d,d'`$ with

```math
p u_1=x+d+O(P^{o(1)}/X),\qquad
p u_2=x'+d'+O(P^{o(1)}/X).
```

The number of indexed pairs projecting to given $`x,x'`$ is bounded by $`\lesssim P^{1+2t}D(x,x')`$. Indeed $`r`$ has to be a common label, there are $`\lesssim P`$ choices of $`p`$, and then the original bins at $`r`$ are fixed. At each of those bins the second row has $`\lesssim P^t`$ choices. Thus (A3) implies that the sum of $`N(x,x')`$ over indexed pairs is $`\lesssim P^{k+6}`$, and a subpower fraction can be kept with

```math
N(x,x')\lesssim P^{4-k}.
```

There are $`\lesssim P^{2k}`$ possible projected pairs. In particular we can take a pair with this bound and at least $`\gtrsim P^2`$ indexed lifts.

Under this projection the original path associated with $`(A,B,C)`$ has record

```math
(A,B,C')=(A,B,pC-A d+B d').
```

Indeed both third coordinates in the proposed identity give the nearest integer to $`A x-B x'`$. The path projects to an original path by using the first entry in every lifted vertex. The new record lies in the sublattice

```math
L(p,d,d')=\{(a,b,c)\in\mathbb Z^3:
c+a d-b d'\equiv0\bmod p\}.
```

This linear transformation of real records is invertible, so condition (E1) of [the energy lemma](energy.md#1-hypotheses) holds separately on each lifted list after projection.

The set of projected records over all indexed lifts of this pair comprises $`\lesssim P^{4-k}`$ nonproportional primitive vectors by $`(A,B)=1`$ and positivity. They lie in a centered parallelepiped

```math
|a|,|b|\lesssim P^2,\qquad |a x-b x'-c|\lesssim P^2/X
```

of volume $`\lesssim P^{13/3-k}`$. If $`\gtrsim P^2`$ **distinct** sublattices occur, take one lift for each of them. We have the hypotheses of the energy lemma with $`\Lambda=\mathbb Z^3`$, $`S=P^g`$, $`M=P^{4-k}`$. This gives the same distinguished sets, on a subpower fraction of these sublattices, inside a common set of small doubling up to the loss of half of each set.

If this small-doubling configuration is excluded, the remaining possibility is that the same sublattice is used many times. More precisely, on a subsequence we must then have a fixed $`\delta>0`$ such that all but a negligible fraction of the indexed pairs with the above record bound have at least $`P^\delta`$ repetitions of their sublattice at the same projected pair. Otherwise by diagonal selection we retain $`\gtrsim P^{2k+2}`$ indexed pairs with subpower repetition, and again pigeonhole the projected pair. For a fixed $`p`$ equality of these sublattices is precisely equality of $`d,d'`$ modulo $`p`$. At fixed $`(p,d,d')`$, with $`d,d'`$ taken modulo $`p`$, there are only subpower many lifts per $`r`$ by the local counts at resolution $`T`$. Thus repetitions require many different $`r`$ on one pair of fine cells.
