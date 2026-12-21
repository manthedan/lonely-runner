# Four steps between fine cells

[Main results](README.md#2-a-graph-lemma) · [Previous chapter](lift.md#5-degrees-of-the-lifted-graph)

## 1. Endpoint ranks

Use any restriction retaining $`\gtrsim K'J`$ edges of [the graph in Lift §5](lift.md#5-degrees-of-the-lifted-graph). Use $`U`$ for a positive size scale and $`u`$ for a left vertex. For the list criterion at the original rows we need the following result.

**Lemma 5.** There are an integer $`e\ge1`$ and a dyadic $`U\ge1`$ with

```math
e U\lesssim K'H^{2w},\qquad
\#\{u:\exists\, (n,e)=1,\ |u-n/e|\lesssim U/T\}
\gtrsim e U H^{-2w}. \tag{17}
```

Here one common subpower factor is allowed in the approximation, and only left vertices of positive degree are counted.

Prune the graph as in Lift §5. Consider paths of length four between left vertices $`u_1,u_2`$ through a middle left vertex $`u`$. Use $`p_i`$ for the label from $`u`$ to the common right vertex $`v_i`$ and $`r_i`$ for the label from $`u_i`$ to $`v_i`$. Write $`I_i,J_i`$ for the respective branches. Require the four rough parts pairwise coprime. Since left degrees are $`\lesssim J`$ and at least $`\gtrsim K'J`$ edges remain, there are $`\gtrsim K'`$ starting vertices. This gives

```math
\gtrsim K'(J Z)^2\asymp_* K'P^4 H^{-2w}
```

paths. For each path,

```math
r_i u_i+I_i-J_i=p_i u+O(H^{o(1)}P/T).
```

Record $`u_1,u_2`$ and

```math
\begin{aligned}
  A&=p_2 r_1,\qquad B=p_1 r_2,\qquad
    C=p_1(I_2-J_2)-p_2(I_1-J_1),\\
  |A u_1-B u_2-C|&\lesssim P^2/T,\qquad A,B\asymp_* P^2,\qquad
    (A,B)\lesssim1.
\end{aligned} \tag{18}
```

There are subpower choices for the path given this record, as in [Fixed Margin Lifts §3](../fixed-margin/lifts.md#3-paths-of-length-four). Factor $`A,B`$ and use the two constraints on $`p_i u`$ modulo one. Differences of two possible solutions have exactly proportional nearest integers after multiplication by $`p_i`$ since $`P^2/T`$ saves a power. Thus there are subpower choices for $`u`$ by $`(p_1,p_2)\lesssim1`$ and spacing. The labels at $`u`$ specify both edges, and the labels at $`u_i`$ specify the other two.

Consider all integer triples satisfying the size upper bounds in (18), allowing signs, with fixed common subpower factors and without gcd restrictions. At rank at most one this gives subpower actual records per pair by the gcd bound. At rank three triangulation with all lattice points as vertices gives $`\lesssim P^6/T`$ per pair, using the volume of the region. Relative to the path count the two ratios are at most

```math
\lesssim K' H^{2w}/P^4,\qquad
  \lesssim K' H^{2w} P^2/T.
```

They save powers. In the first the exponent is at most

```math
\chi+2b-4\mu\le1-2\mu_0+4s<0
```

by (6) and $`\mu_0\ge1-s/3`$. In the second it is at most $`2b+\mu-\gamma\le5s-1<0`$.

## 2. Rank two

Retain a dyadic count $`g_*`$ of all triples per rank-two endpoint pair, keeping $`\gtrsim K' P^4 H^{-2w}`$ paths. Take only pairs with two linearly independent **actual records**. This loses negligibly by exactly the rank-one count above. Put $`W=P^4/g_*`$. The number of different endpoint pairs in use is

```math
\gtrsim K' W H^{-2w},\qquad W\lesssim K'H^{2w}.
```

For each pair the projection of the plane to the first two coordinates has rank two. Indeed proportionality there would extend to the last coordinate by cross multiplication, since $`P^4/T`$ saves a power as $`3\mu-\chi-\gamma\le\mu-\gamma<0`$.

Thus there are unique real rational numbers $`u_1^\circ,u_2^\circ`$ satisfying all the equations

```math
A u_1^\circ-B u_2^\circ=C.
```

With $`m`$ the least common multiple of their reduced denominators,

```math
m\lesssim W,\qquad
|u_i-u_i^\circ|\lesssim W/(m T). \tag{19}
```

Indeed, as in [Fixed Margin Lifts §4](../fixed-margin/lifts.md#4-many-approximants-of-one-denominator), scale the first two coordinates by $`P^2`$ and the residual by $`P^2/T`$, dividing by the respective quantities. Triangulation in the scaled plane supplies two independent integer difference vectors with scaled area $`\lesssim1/g_*`$. Their first-coordinate-pair determinant is nonzero and bounded in modulus by $`\lesssim W`$. It is a multiple of $`m`$. The other two minors in the coordinates involving the residual and Cramer's rule give (19).

Let $`n(e,U)`$ count left vertices with reduced approximant $`n/e`$ in the band

```math
U\le\max(1,T|u-n/e|)<2U,\qquad U\text{ dyadic}.
```

Use $`eU\lesssim W`$ with subpower slack covering (19). We may restrict approximants so long as those actually used at the endpoints are included. This point will be useful below.

By (19), Cauchy over divisors and dyadic bands, and the count of multiples of $`e`$,

```math
\begin{aligned}
  K' W H^{-2w}
  &\lesssim \sum_{m\lesssim W}
    \left(\sum_{e\mid m,\ mU\lesssim W} n(e,U)\right)^2\\
  &\lesssim \sum_{e,U}\frac{W}{eU}\,n(e,U)^2.
\end{aligned} \tag{20}
```

In particular (17) follows if $`\sum_{e,U} n(e,U)\lesssim K'`$.

## 3. The smaller losses

Suppose $`w\le.2`$. We use the [one-family witness bounds (16)–(17)](../threshold-cubics/mixed.md#2-an-estimate-for-one-family) directly. Take $`e\asymp E`$ at a common dyadic $`U`$ and $`n(e,U)\asymp n`$ at $`D`$ denominators contributing a subpower fraction in (20). Write $`M_*=E U\lesssim W`$. Then

```math
D n^2\gtrsim K'M_* H^{-2w}.
```

If $`D n\lesssim K'`$ we are done. Otherwise, on a subsequence $`Dn/K'`$ grows by a power. With spacing $`\gtrsim1/T`$ and $`M_*/T`$ saving a power, the cited bounds give

```math
\frac{D n}{K'}\lesssim \frac{D M_*}T+
  \frac{D^{1/4} M_*^{5/4}}{\sqrt{n T}},
  \qquad \frac{Dn}{K'}\lesssim \frac{M_*^2}T.
```

If the first term suffices, $`n\lesssim K'M_*/T`$, giving

```math
H^{-2w}\lesssim\frac{D n^2}{K'M_*}\lesssim K' M_*^2/T^2.
```

If the second suffices, rearranging gives the same bound with the rightmost quantity raised to the power $`1/3`$. Both are impossible, since

```math
H^{6w}K'M_*^2/T^2\lesssim
H^{10w+\chi-2\gamma-2\mu}
```

saves a power by $`w\le.2,\ \chi\le3,\ \gamma>1.8,\ \mu>.9`$.

## 4. The remaining case

For $`w>.2`$ we have $`\zeta=0`$ by [Lift §5](lift.md#5-degrees-of-the-lifted-graph). We will retain $`\gtrsim K'J`$ edges with **one real rational assigned per vertex** so that at each of these edges, of label $`p`$ and branch $`I`$, the assignments satisfy

```math
p u^\circ-v^\circ=I. \tag{21}
```

The assignments need no approximation hypothesis. Repeat §§1–2 on these edges. The two actual independent records at each endpoint pair now force the two approximants in (19) to be the assigned values at those endpoints, by elimination and uniqueness. Thus we can use only the assigned values in (20), making the total incidence count at most $`\lesssim K'`$ and proving Lemma 5.

To obtain (21) we first [find common residues by a planar sieve](planes.md), then [use pairs of paths](digits.md). A useful strict gap for the sieve is

```math
W^2/(T P^2)\lesssim
H^{\chi+4b-\gamma-3\mu}. \tag{22}
```

By (6) and $`\chi=\alpha+2\mu_0,\ \gamma=\nu-\mu_0`$, the exponent is at most

```math
\alpha+8s-\nu-5(\mu_0-\mu)\le 9s-2<0.
```

## 5. Projecting back to the original rows

We derive [Lemma 4](lift.md#1-the-claim-needed-from-a-lift) from (17). Recall that a left vertex is the center of a cell with a representative edge pair from [Lift §3](lift.md#3-at-a-fixed-pair-of-labels). Use again $`p_i,I_i`$ for the two original labels and branches. For each vertex of (17) take one of its retained tuples, with its integer $`j`$ and a fraction $`n/e`$ from (17). Write

```math
x_i^\circ=p_{3-i}\frac n e+\frac{I_i-j}{p_i}.
```

These are real lifts with

```math
|x_i-x_i^\circ|\lesssim U/X,\qquad
p_i x_i^\circ-I_i=\Sigma n/e-j.
```

Indeed $`p_i x_i=y+I_i+O(1/Y)`$ and $`(y+j)/\Sigma`$ is within $`O(1/T)`$ of the left vertex. This proves the desired equality. It remains to check list membership.

Put $`g_i=(e,p_{3-i})`$. The reduced denominators $`d_i`$ of $`x_i^\circ`$ divide

```math
(e/g_i)\operatorname{den}(w_i)
```

by (14), with $`w_i`$ fixed in the system and of subpower denominator. Take common $`d_i`$ in both roles at a subpower loss by the divisor bound. For a common dyadic $`U_*\asymp_* U`$ large enough for the two approximations,

```math
d_i U_*\lesssim e U/g_i\lesssim K H^{2b}/g_i.
```

Since $`K H^{2b}/X`$ saves a power, an original row $`x_i`$ determines $`x_i^\circ`$ uniquely at fixed $`d_i`$. Thus modulo one it specifies $`p_{3-i} n/e`$ by the fixed shift $`w_i`$, giving $`\lesssim g_i`$ choices of $`n/e`$.

For fixed $`n/e`$ these vertices are within $`\lesssim U/T`$ of that fraction. By $`P U/T\lesssim K H^{2b}/X`$ saving a power, (14) and spacing of the left cells leave subpower many vertices for this $`x_i`$ and $`n/e`$: multiplication by $`p_{3-i}`$ is injective on this interval and its image has to be within $`\lesssim1/X`$ of $`x_i+w_i`$ modulo one. Consequently (17) gives

```math
n_{d_i}(U_*)\gtrsim e U H^{-2w}/g_i
\gtrsim d_i U_* H^{-2b}
```

for both indices. The fixed $`\delta`$ in (11) absorbs the subpower losses. Thus both fractions are on their respective lists. This proves Lemma 4.

We proceed to [the classes and the contradiction](classes.md).
