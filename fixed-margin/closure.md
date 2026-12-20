# Conditional entropy and paths in one denominator

[Main result](README.md#2-graph-formulation) · [Previous chapter](lifts.md)

## 1. Full label degree

Use [Lemma 3](classes.md#2-sharing-another-label) for the graph fixed in [Classes §1](classes.md#1-branches-and-classes). We first show

```math
\ell\asymp_* P. \tag{15}
```

Put $`t=\log_P(P/\ell)`$ and $`\beta=\log_P K`$. Use Shannon entropy $`\mathcal H`$ with logarithms to base $`P`$. All random variables below have only polynomially many values, so events of probability $`o(1)`$ cost $`o(1)`$ in entropy bounds, by adjoining the event indicator.

Choose a uniform row $`\mathsf X`$ and conditionally on it choose $`\mathsf P,\mathsf Q_1,\ldots,\mathsf Q_m`$ independently and uniformly among its labels, for any fixed $`m\ge1`$. Let $`\mathsf Y`$ be the image bin of the edge labeled $`\mathsf P`$ and $`\mathsf C`$ its unique rich class there if it has one, otherwise a dummy symbol. For each $`i`$ and every fixed $`0<\eta<.1`$, the edge paired with $`\mathsf Q_i`$ is good with probability $`1-o(1)`$. Indeed the probability per pair is $`\lesssim1/(K\ell^2)`$, so the power saving of Lemma 3 suffices.

The total number of classes of size at least $`P^{1-\eta}`$ is $`\lesssim K\ell/P^{1-\eta}`$ by the total membership bound in Classes §1. Each class has at most $`\lesssim P`$ edges by the fixed-label bound there, so at most $`\lesssim\ell P^\eta`$ labels occur at the rows of at least $`P^{1-\eta}`$ of its edges. Also the class and label $`\mathsf P`$ determine the edge up to subpower choices, except for the dummy case. These observations give

```math
\begin{aligned}
  \mathcal H(\mathsf Y,\mathsf C)&\le\beta-t+o(1),\\
  \mathcal H(\mathsf Q_i\mid\mathsf Y,\mathsf C)&\le1-t+o(1),\\
  \mathcal H(\mathsf X\mid\mathsf Y,\mathsf C,\mathsf P)&=o(1),
\end{aligned}
```

by taking arbitrarily small fixed $`\eta`$ in the first two bounds.

Write $`\mathbf Q=(\mathsf Q_1,\ldots,\mathsf Q_m)`$. The joint entropy of $`\mathsf X,\mathsf P,\mathbf Q`$ is $`\beta+(m+1)(1-t)+o(1)`$. Applying the chain rule in the order $`\mathsf Y,\mathsf C,\mathbf Q,\mathsf P,\mathsf X`$ yields

```math
\mathcal H(\mathsf P\mid\mathbf Q)
  \ge\mathcal H(\mathsf P\mid\mathsf Y,\mathsf C,\mathbf Q)
  \ge1-o(1).
```

The labels are exchangeable and conditioning only reduces entropy. Hence their joint entropy is at least $`m+1-o(1)`$, and $`(m+1)t\le\beta+o(1)`$. Since $`\beta`$ is bounded and $`m`$ can be arbitrarily large, this proves (15).

## 2. Bounding the total incidence counts

Let $`\eta`$ tend to zero sufficiently slowly in Lemma 3 that a positive proportion of all pairs are good. Keep one such pair per represented first edge. Thus we have $`\gtrsim KP`$ first edges, each assigned its unique rich class $`C(y,f)`$ with $`f=a/e`$, and a witness $`\overline U`$ as in Lemma 3. Keep a common $`\overline U`$, common dyadic ranges $`e\asymp E`$ and

```math
U\le\max(1,Y|y-f|)<2U,
```

and one common value of $`d`$ in [Classes (9)](classes.md#1-branches-and-classes). These selections cost only subpowers, since $`d\lesssim1`$. We have $`U\le\overline U`$ and $`E\overline U\le\Delta`$ using dyadic lower ends for $`E`$.

At each bin there are $`\lesssim1`$ classes of size at least $`P^{1-\eta}`$, by (15) and the total memberships bound per bin. Thus the number of denominators $`e`$ still in use satisfies

```math
D\lesssim \frac{KP^{50\delta}}{E\overline U},
\tag{16}
```

since each such denominator had that many witness bins in the sense of Lemma 3, namely at least $`e\overline U P^{-50\delta}`$. Also the sum over $`e`$ of the numbers of bins on the retained edges is $`\lesssim K`$.

At the incident row $`x`$ define

```math
x^\circ=(f+I)/p=b/(e d).
```

This is in reduced form, since $`a+e I`$ is coprime to $`e`$ and has gcd $`p/d`$ with $`p`$. We have $`|x-x^\circ|\lesssim U/X`$ by the edge equation. Choose $`U_*\asymp_* U`$ uniformly large enough for all these approximations. Write $`m_e=n_{e d}(U_*)`$ for the corresponding occupancy of rows in [the original graph](README.md#2-graph-formulation). We claim

```math
\sum_e m_e\lesssim K. \tag{17}
```

Otherwise select $`D_*`$ distinct denominators with $`m_e\asymp m`$ and $`D_*m/K`$ growing by a fixed power. Put $`W_*=E d U_*\asymp_* E U`$. We have $`W_*\lesssim KP^{100\delta}`$, so $`W_*/X`$ saves a power, and

```math
K W_*^2/X^2\lesssim P^{-1+200\delta+8\sigma}.
```

Apply [the one-family witness estimate (16)](../threshold-cubics/mixed.md#2-an-estimate-for-one-family) to the denominators $`e d`$. Its hypotheses hold by row spacing, these bounds and $`D_*m/K`$ growing by a power. This gives

```math
\frac{D_*m}{K}\lesssim
  \frac{D_*W_*}{X}
  +\frac{D_*^{1/4} W_*^{5/4}}{\sqrt{m X}}.
```

Here the last term uses $`D_*`$ distinct denominators all on a common dyadic scale, splitting once more if necessary.

Using $`D_* m\ge K`$ in the second alternative,

```math
m\lesssim\frac{K W_*}{X}+
  W_*\left(\frac{K W_*^2}{X^2}\right)^{1/3}
  \lesssim W_* P^{-.3}.
```

But (16) and $`D_*m\ge K`$ imply $`m\gtrsim W_* P^{-50\delta}`$. This contradiction proves (17).

## 3. Paths at one denominator

Group the retained edges by $`e`$. For each group take only its incident rows and bins, forming a bipartite graph. The total number of vertices summed over all groups is $`\lesssim K`$ by (17) and the bin bound of §2. The total number of edges is $`\gtrsim KP`$. Every vertex has degree $`\lesssim P`$ by row labels and (15) with Classes §1. Thus we can prune all the graphs iteratively at one minimum degree $`\gtrsim P`$ while retaining $`\gtrsim KP`$ edges in total, taking the threshold a sufficiently small subpower times $`P`$. Write $`r_e`$ and $`s_e`$ for the final numbers of rows and bins in each nonempty graph. Thus

```math
r_e\asymp_*s_e,\qquad \sum_e r_e\gtrsim K. \tag{18}
```

All subpower estimates here apply uniformly to the remaining groups.

Fix a nonempty group. Its rational lifts $`x^\circ=b/(e d)`$ and $`f=a/e`$ are unique at each row and bin respectively by spacing of fractions with given denominator. Indeed $`e d U_*/X`$ and $`e U/Y`$ both save powers. Set

```math
z_x=X(x-x^\circ),\qquad z_y=Y(y-f).
```

For every edge with $`l=p/d`$ one has

```math
l b\equiv a\pmod e,\qquad
z_y=(p/P)z_x+O(H^{o(1)}). \tag{19}
```

Indeed $`p x^\circ=f+I`$ exactly. In particular $`l`$ and $`a`$ are units modulo $`e`$. A fixed label at either vertex leaves $`\lesssim1`$ choices of edge by the row label and class bounds.

Starting at any bin $`y`$ take a path of length twelve, ending at a bin $`y'`$. Write $`A`$ for the product of $`l`$ on odd steps and $`B`$ for the product on even steps. Each is $`\asymp_* P^6`$ since $`d\lesssim1`$. Repeated use of (19) gives

```math
A a_{y'}\equiv B a_y\pmod e,\qquad
|A z_{y'}-B z_y|\lesssim P^6,
```

where $`a_y,a_{y'}`$ are the respective numerators. For fixed $`y',A`$, the integer $`B`$ lies in one residue class modulo $`e`$ and an interval of length $`\lesssim P^6/U`$. Indeed when $`U>1`$ we have $`|z_y|\ge U`$, and when $`U=1`$ we can just use the size of $`B`$. Thus there are $`\lesssim P^6/(e U)`$ choices for $`B`$, since $`e U\le\Delta<P^6`$. Each pair $`A,B`$ accounts for $`\lesssim1`$ paths from $`y`$ by factoring the two integers and using the fixed-label bound.

The number of paths from the given $`y`$ is $`\gtrsim P^{12}`$ by the minimum degree. Hence $`s_e\gtrsim e U`$, so $`r_e\gtrsim E U`$ by (18). In particular $`E U\lesssim K`$. Now (18) gives

```math
\sum_e n_{e d}(U_*)^2
  \ge\sum_e r_e^2\gtrsim K E U.
```

This contradicts [the original occupancy bound (2)](README.md#2-graph-formulation), since the denominators $`e d`$ are distinct, of scale $`E d`$, and $`E d U_*\asymp_* E U\lesssim K`$. This proves [Lemma 2](README.md#2-graph-formulation).
