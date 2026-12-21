# A second minimization

[Main results](README.md#2-a-graph-lemma) · [Previous chapter](compression.md)

## 1. The allowed parameters

Keep the limiting exponents $`\mu_0,\nu,\alpha,l,t_0`$ obtained in [Compression §3](compression.md#3-a-lower-bound-on-the-row-degree). We now enlarge the class of graphs, retaining the exponents

```math
K\asymp_* H^\chi,\qquad X/K\asymp_* H^\gamma,\qquad
\chi=\alpha+2\mu_0\le3,\qquad
\gamma=\nu-\mu_0\ge 2-s>1.8.
```

Use the row and bin hypotheses of [Lemma 3](README.md#2-a-graph-lemma) with these exponents and

```math
Y=X/P,\qquad
P\asymp_* H^\mu,\qquad \ell\asymp_* H^l,\qquad
l\le\mu\le\mu_0.
```

We no longer require $`K/P^2\le H`$, and $`Y`$ changes with $`P`$. Require (2) with exponent $`c_0`$ from [Compression §1](compression.md#1-a-shortest-label-scale) and constant one. The previously obtained sequence qualifies.

Choose the least possible $`\mu`$ by diagonal selection as there. Define

```math
\lambda=P/\ell,\qquad t=\mu-l,\qquad
\beta=2\mu-\gamma,\qquad b=\max(2t,\beta).
```

Then

```math
0\le b=\max(2t_0,\beta_0)-2(\mu_0-\mu)
  \le 2s<.4, \tag{6}
```

where $`\beta_0=3\mu_0-\nu`$. Use $`\asymp_*\ell`$ labels per row. All counts below refer to this second graph.

## 2. The new label scale

For any restriction retaining $`\gtrsim K\ell`$ edges, there is still no common bin feature with divisor growing by a fixed power as in [Compression §2](compression.md#2-common-divisors). Indeed its proof uses $`K P/X`$ saving a power and the bound $`R=K\ell^2/P^2`$ on the number of bins, both valid here. The proof allows errors $`\lesssim1/Y`$ at each bin and subpower multiplicity for each row and label, by counting neighboring bins in (3).

In the [repeated path bound (3)](../fixed-margin/prefix.md#1-the-length-of-the-labels) use the present graph with $`R_0,F`$ for the row and bin divisors there, and $`S=P/(R_0 F)`$. Thus for each fixed integer $`n\ge1`$, putting $`D_*=R_0 S^n`$, we cannot have all three ratios

```math
K/(D_*^2 F^n),\qquad K D_*/(R_0^2 X F^n),\qquad
D_*^2/(R_0 X)
```

saving fixed powers. As explained there, this calculation uses spacing, (2), polynomial scales and the bin count, with the present $`P\lesssim H`$. In particular the unreduced approximation bound used in the endpoint count follows from (2) by summing over divisors as in Compression §2.

On $`\gtrsim K\ell`$ edges these bin features have at most subpower many choices per bin by the frequent-divisor threshold there. Keep a maximizing one per bin. The common-feature exclusion therefore gives $`F\lesssim1`$. Also $`R_0\lesssim P/\ell`$ by row frequency and counting multiples. Thus $`S\gtrsim\ell`$. Take $`n=2`$. The first ratio saves a power since $`D_*\asymp_* P S\gtrsim\ell^2`$ and $`4l>3`$. The third ratio is $`P^2/K`$ times the second, with $`P^2\lesssim K`$.

The second is at most $`P^2 K/X`$ up to subpowers. We conclude

```math
\mu\ge\gamma/2>.9. \tag{7}
```

## 3. Excluding a small factor

Suppose on $`\gtrsim K\ell`$ edges their labels each have a divisor $`d`$ of dyadic scale $`D`$, with limiting exponent positive and at most $`.4`$. Write each such label as $`a d`$ with $`a\asymp_* A=P/D`$. Choose one factorization per edge.

Apply [the two-layer construction](../fixed-margin/prefix.md#3-putting-a-small-divisor-last), exposing $`a`$ first and $`d`$ last. In detail, use intermediate bins at resolution $`A/X`$. Record full paths, with an edge keyed by its ends and label in each layer. At a fixed vertex and outgoing label the number of forward edges is subpower by spacing. We use the [degree selection of Smooth Paths §2](../smooth-paths/README.md#2-choosing-one-factor-to-repeat) to get scales $`L_i,U_i`$ of forward and reverse degrees in each layer, $`i=1,2`$. This selection uses the number of layers, retained path count and degree bounds. It gives

```math
L_1 L_2\gtrsim\ell,\qquad U_1 U_2\gtrsim P^2/\ell
```

from $`\gtrsim K\ell`$ initial paths in the selection, $`\lesssim K`$ rows, and $`\lesssim R`$ final bins. There remain $`\asymp_* K`$ rows. The first layer has $`\gtrsim K L_1`$ edges, whose multiplicities at their ends have sum of squares $`\gtrsim K L_1 U_1`$. Thus (3) gives $`L_1 U_1\lesssim A^2`$, since $`K A/X`$ saves a power. It follows that $`L_2 U_2\gtrsim D^2`$.

If $`L_2\lesssim1`$, take just the first layer. We have $`\gtrsim\ell`$ distinct labels per row. Each terminal bin of the full path has $`\lesssim D^2`$ intermediate predecessors by counting last labels and integer branches. Thus at most $`\lesssim R D^2=K\ell^2/A^2`$ intermediate bins are needed. This would be another graph in §1 with smaller limiting label exponent. Its occupancy is inherited without changing exponents or constants, since we only deleted rows. Hence $`L_2`$ grows by a fixed power on a subsequence.

Now use [Smooth Paths §§3–7](../smooth-paths/README.md#3-frequent-divisors-and-common-copies) with $`j=2`$. The two products needed there in (3) are precisely the bounds just proved. Direct edges consist of a first and a last edge joined at the intermediate vertex, with the indicated product label even for a new concatenation. Each is accurate at the terminal bin up to $`\lesssim1/Y`$. At a fixed row and product label the multiplicity is subpower by factoring and the single-layer bounds. As there are $`\gtrsim K L_1 L_2\gtrsim K\ell`$ direct edges, the bin feature $`F`$ of that construction must be subpower by §2 above. Indeed we can retain one maximizing feature per bin after the subpower copying, losing only a subpower.

As in [Smooth Paths §4](../smooth-paths/README.md#4-a-common-normalization) the adjusted last scale $`S`$ grows by a positive power, say with limiting exponent $`u`$, and $`S\lesssim D`$. Only the choice of repetition count needs changing. For

```math
D_*=(P/F) S^n
```

we choose $`n`$ fixed such that

```math
K/D_*^2,\qquad K D_*/X,\qquad D_*^2/X \tag{8}
```

all save powers. If $`u\le.3`$, choose the first $`n\ge1`$ with $`\mu+n u>\chi/2`$. Then $`\mu+n u\le\chi/2+.3\le1.8`$.

For $`.3<u\le.4`$ take $`n=2`$, giving $`1.5<\mu+2u\le1.8`$ by (7). Thus (8) holds in both cases by $`\gamma>1.8`$, $`\chi+\gamma\ge2\mu+\gamma>3.6`$. The remaining repeated-step and recovery proof there uses only the frequency bounds supplied by its §4, a fixed number of repetitions and $`D_*/X=o(1)`$. Its endpoint ratios are exactly (8), with the required occupancy following from (2) as in §2 above. We obtain the same contradiction.

## 4. The surviving labels

Fix $`2s<\theta<.4`$. By §3, after negligible deletions every label $`p`$ satisfies

```math
\prod_{\substack{r^a\parallel p,\ r\ {\mathrm{prime}}\\r\le H^\theta}}
r^a\lesssim1. \tag{9}
```

Indeed if this product exceeds $`H^\xi`$ for fixed $`0<\xi<.4-\theta`$ on $`\gtrsim K\ell`$ edges, multiply those prime factors successively up to the first product above $`H^\xi`$. Its exponent is at most $`\xi+\theta`$. Select a common dyadic band and apply §3. Let $`\xi`$ tend sufficiently slowly to zero.

Write $`p^\sharp`$ for the complementary part supported on primes $`>H^\theta`$. We may discard all labels for which $`p^\sharp`$ is not squarefree, since there are $`\lesssim P H^{-\theta}`$ such labels by summing $`P/r^2`$ over $`r>H^\theta`$, and $`\theta>t`$. Also by (3) at $`J=K,L=P,T=X`$ the sum of squares of edge multiplicities at fixed label and bin is $`\lesssim K P`$. Discard edges at multiplicity exceeding a sufficiently large subpower times $`\lambda=P/\ell`$.

Keep $`\asymp_* K`$ rows of degrees $`\asymp_*\ell`$, dropping those with too few remaining labels, and write $`\mathcal L_x`$ for the labels at $`x`$. Each bin now has $`\lesssim P\lambda`$ edges.
