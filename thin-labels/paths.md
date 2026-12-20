# Four steps at unequal degrees

[Main results and proof index](README.md)

Use [Graph reductions](ranges.md#3-retaining-a-family-of-systems). In particular $`P^4/T`$ saves a power since $`T\asymp_*P^{k+8/3}`$.

## 1. Few right vertices

Suppose $`d\ge1+\sigma-2t`$. We have

```math
\rho\ge 1-t+c\ge 1,\qquad l\ge 2/3-\sigma>0.
```

Use $`U`$ in both roles of the path calculation in [Finer Rows, Counts §1](../finer-rows/counts.md#1-few-right-vertices). Its bounds using (9) give

```math
g_0=2(l+\rho)-r\ge 5-3\beta-k=4-k>\max(0,10/3-k).
```

Thus the first rank comparison is strict. The degree requirements hold by the fixed-label bounds, since $`t<\rho`$. We obtain

```math
W\lesssim P^{4-g_0}\lesssim P^k,\qquad
W^2/T\lesssim P^{k-8/3}.
```

Apply [Active Lifts, Candidates §§1–4](../active-lifts/candidates.md#1-the-records) as in [Paired Lattices, Ranges §2](../paired-lattices/ranges.md#2-few-right-vertices). We have one rational value assigned per left and right vertex, satisfying on $`\gtrsim P^{r+l}`$ edges

```math
p u_*^\circ-v^\circ=J_p,\qquad
b\max(1,T|u_*-u_*^\circ|)\lesssim W,
```

where $`b`$ is the reduced denominator of $`u_*^\circ`$. Indeed the value on the left is chosen among the candidates there with this bound. Discard labels dividing $`b`$ at each such left vertex, negligible since $`l>0`$. Now $`v^\circ`$ has denominator $`b`$ as well.

Count from the right in this assigned graph. Restrict to a common dyadic scale $`V`$ for $`\max(1,T|u_*-u_*^\circ|)`$ carrying the full edge exponent. It gives

```math
\max(1,X|v-v^\circ|)\asymp_* V
```

by (10) and its exact counterpart. Prune low degrees on both sides, retaining left and right degree exponents $`l,\rho`$. This is possible by the original count and degree bounds.

Fix a denominator $`b`$ in use. Each edge preserves it, so among vertices with this denominator the two degrees are unchanged. Write $`n_L,n_R`$ for these left and right counts. Thus $`n_L\asymp_*n_R P^{\rho-l}`$. Count four-step paths from the right with four distinct labels, obtaining $`\gtrsim n_R P^{2(\rho+l)}`$ by the degree bounds.

At fixed right endpoints $`v_1,v_2`$ use the [reverse records](../paired-lattices/reverse.md#1-path-records) at the present resolutions $`T,X`$. There are coprime products $`A,B`$ of two labels apiece and an integer $`C`$ with

```math
A v_1^\circ-B v_2^\circ=C,\qquad
|A e_1-B e_2|\lesssim P^2,\qquad e_i=X(v_i-v_i^\circ).
```

Indeed use the exact equations and the equations with errors in parallel. The first equation gives an index-$`b`$ congruence lattice on $`A,B`$. When $`V`$ has positive exponent the strip in the second equation has area $`\lesssim P^4/V`$ within the size box $`|A|,|B|\lesssim P^2`$. For $`V`$ subpower use the whole box. Thus the coprime pairs cost $`\lesssim 1+P^4/(bV)\lesssim P^4/(bV)`$ by triangulation and primitivity, since $`bV\lesssim W`$. Each gives subpower choices of path. Factor $`A,B`$ to obtain the labels. At the right vertices the assigned value fixes the branch modulo the incident prime since $`p\nmid b`$. Hence the edge from that vertex has subpower choices, as does each edge taken from the left given its label.

Comparing the counts gives

```math
n_L\gtrsim b V P^{3\rho+l-4}. \tag{12}
```

Multiplying by the second system prime $`r_2`$ to return to the original rows gives $`n_L\lesssim b V P^{c'+\sigma-1}`$. Here are the details. Put $`b'=b/(b,r_2)`$. Each projected row lies within $`\lesssim V/X`$ of a reduced fraction of denominator $`b'`$, so (FR 9) in [Graph reductions §2](ranges.md#2-graphs-with-two-kinds-of-edges) applies. The fraction is unique modulo one since $`b'V\lesssim P^k`$ and $`P^k/X`$ saves a power. It admits at most $`(b,r_2)`$ lifts to fractions of denominator $`b`$ modulo one. For each lift the location $`u_*`$ is within $`\lesssim V/T`$ of that lift and $`r_2u_*`$ equals the projected row to within $`\lesssim1/X`$ modulo one. Since $`r_2V/T\lesssim V/X`$ saves a power, these conditions give only subpower choices by the local count at scale $`T`$.

But by (9) and (11),

```math
3\rho+l-4-(c'+\sigma-1)
  \ge 1-4t+2c-2\sigma-2E
  \ge 1-2t-2E\ge 1/3.
```

This contradicts (12).

## 2. Selected middle edges

We have $`d<1+\sigma-2t`$. Select a common left-degree band on the selected graph $`A`$ preserving the edge exponent, retaining the full system count up to subpowers. Denote its left count and degree exponents by $`s,j`$. We have

```math
s\le k,\qquad s+j=k-2t-d+\theta,\qquad j>0.
```

Write $`J=j+\rho`$, so that $`s+J=r+l+\theta`$. At one of these left vertices $`u`$ take two legs in (10) through $`v_i`$ to endpoints $`u_i`$ in $`U`$, using respective label pairs $`(q_i,p_i)`$. Thus

```math
q_i u-v_i=I_i+O(P^{o(1)}/X),\qquad
p_i u_i-v_i=J_i+O(P^{o(1)}/X).
```

Use four distinct primes on this path. There are $`\asymp_*P^{s+2J}`$ paths in each system by the degree bounds and $`\rho\ge2t>t`$. Take

```math
G=s+2J-2r=2(l+\theta)-s\ge10/3-k>0.
```

In fact $`l+\theta\ge2-t-E\ge5/3`$ by (9), (11). The records of [Active Lifts, Candidates §1](../active-lifts/candidates.md#1-the-records) are

```math
A=q_2p_1,\quad B=q_1p_2,\quad C=q_1(I_2-J_2)-q_2(I_1-J_1),
  \qquad |A u_1-B u_2-C|\lesssim P^2/T. \tag{13}
```

Here $`A`$ as a coordinate is distinct from the name of the selected graph. The triples are primitive by $`(A,B)=1`$, with subpower path multiplicity at fixed endpoints by the cited argument.

At each pair $`u_1,u_2`$ we may specify any real linear plane of records. We claim that the records in the specified planes cannot account for $`\gtrsim P^{s+2J}`$ paths in a sequence of these systems.

Indeed assume otherwise. As in [Path Repetitions, Alternative §2](../path-repetitions/alternative.md#2-excluding-a-single-plane-per-pair), the pairs with fewer than two independent actual records in the plane cost a negligible number by $`G>0`$. Counting integral records in the plane alone within the bounds in (13), with $`|A|,|B|\lesssim P^2`$, permits the [rank-two argument](../double-angles/paths.md#2-rank-two) even if other records are outside the plane. It uses $`P^4/T`$ saving a power. Dyadic selection as in Candidates yields its (11)–(12) with

```math
W\lesssim P^{4-G},\qquad
W^2/T\lesssim P^{5+\beta-k-2G}
  \lesssim P^{k-4/3}\lesssim P^{4/3}. \tag{14}
```

Apply [Finer Rows, Counts §2](../finer-rows/counts.md#2-mixed-four-step-paths) from this point on. Explicitly the candidate transport applies since the exponent in (14) is below two, as explained in [Ranges §3 there](../finer-rows/ranges.md#3-the-candidate-parameter). With $`\omega=1/3`$, the [pairing lemma](../finer-rows/pairing.md) applies since $`2\omega<\theta`$ and $`\omega<\rho`$. It follows that one can choose one candidate at each of $`\gtrsim P^s`$ vertices matching $`\gtrsim P^J`$ legs there. The resulting right values match $`\gtrsim P^\theta`$ selected edges at one right vertex, giving $`\gtrsim P^{\theta-\sigma}=P^{1+o(1)}`$ distinct labels since the selected multiplicity there is $`\lesssim P^\sigma`$. This contradicts the power exclusion at (FR 13), recorded after (10). The proof uses only one system at a time and hence the exclusion is uniform, by taking a sequence of worst systems if necessary.
