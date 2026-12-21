# Energy in the directions of the pattern

[Main results and proof index](README.md)

## 1. The criterion

Use the notation of [the theorem with several scales](README.md#2-several-scales-satisfying-a-linear-system), with $`0\in P`$. The differences between points of a copy belong to the space

```math
W=\sum_{M\in P} M U,\qquad m=\dim W.
```

Fix a rational linear isomorphism $`T:\mathbb Q^m\to W`$. Write $`D=T(A^m)`$, taking $`A^0`$ to be a singleton and $`D=\{0\}`$ if $`m=0`$. For instance, for a horizontal two-point pattern in the plane we can use $`T(a)=(a,0)`$, so the energy counts horizontal differences only.

**Theorem.** In the several-scale alternative, one can drop the spanning assumption by using $`\mathcal E(E,D)`$ in both energy tests, replacing $`N^{3d}`$ by $`N^{d+2m}`$. Thus the two implications for the same $`A`$ are

```math
\begin{aligned}
  \mathcal E(E,D)\ge\epsilon N^{d+2m}
  &\quad\Longrightarrow\quad C_{P,L}(E,A)\ge\delta N^{d+r},\\
  C_{P,L}(E,A)\ge\epsilon N^{d+r}
  &\quad\Longrightarrow\quad \mathcal E(E,D)\ge\delta N^{d+2m}.
\end{aligned}
```

The constants may also depend on $`T`$. We can choose one color and exponent simultaneously here and for the earlier sufficient criteria, before choosing $`E`$. The converse uses the unrestricted count. For the forward implication retain all the color, power, divisibility and winning conditions. When $`E\subseteq V^d`$ retain distinct values of distinct forms. For nonproportional forms impose the pair-height requirement whenever at least one is a powered scale $`b^e y_i`$ or a coordinate of a point $`x+My`$ whose coordinate projection on $`W`$ is nonzero. The separate implication from density in $`A^d`$, with its full pair-height requirement, remains as in the main theorem.

## 2. From many copies to energy

Use the same failure sequence, height reduction and choice of $`A`$ as in [the height argument](energy.md#3-heights-and-quantifiers). Multiplication of $`A`$ and $`E`$ by a common integer scales $`D`$ by that integer and preserves the energy. Work first in the divided coordinates, so $`A`$ lies in the [chosen box](scales.md#1-a-common-set-of-speeds).

Suppose there are $`\gg N^{d+r}`$ copies. Apply [the converse argument](energy.md#2-from-copies-to-energy), keeping the original dimensions $`d,r`$ and the spaces $`W_M=M U`$. Its construction of $`G_M`$ now gives

```math
My\in G_M\quad(y\in A^s\cap U),\qquad
|G_M+G_M-G_M|\ll N^{\dim W_M},\qquad
D\subseteq\sum_{M\in P}G_M.
```

Indeed the sum map from the direct sum of the $`W_M`$ onto $`W`$ has a rational right inverse. Composing with $`T`$ supplies the required fixed rational linear combinations of elements of $`A`$.

As before the set $`X`$ of anchors admitting $`\gg N^r`$ scales has $`|X|\gg N^d`$ and satisfies $`|X+G|\ll|X|`$ for $`G=\bigcup_{M\in P}G_M`$. We need a large subset with small growth under addition of $`D`$. A single minimal-growth subset may be too small when $`m<d`$.

Start with $`X`$ and let $`Y`$ be the set remaining at each step. While $`|Y|\ge |X|/2`$, remove a nonempty subset $`Z\subseteq Y`$ minimizing $`|Z+G|/|Z|`$. This ratio is bounded by $`K_0=2|X+G|/|X|`$. The same minimal-growth argument gives $`|Z+D|\le K_0^{|P|}|Z|`$. The removed subsets are disjoint and their union $`X_*`$ has size at least $`|X|/2`$. Summing gives $`|X_*+D|\le K_0^{|P|}|X_*|`$. Thus

```math
\mathcal E(E,D)\ge \frac{|X_*|^2|D|^2}{|X_*+D|}
  \gg N^{d+2m},
```

since $`|D|=|A|^m`$. This also works when $`m=0`$.

## 3. From energy to many copies

Suppose $`\mathcal E(E,D)\gg N^{d+2m}`$. For $`z\in E`$ put

```math
F_z=\{a\in(A-A)^m:z+T a\in E\}.
```

Since $`D-D=T((A-A)^m)`$, we have

```math
\mathcal E(E,D)\le |D|\sum_{z\in E}|F_z|.
```

Also $`|D|\le N^m`$ and every $`|F_z|`$ is $`O(N^m)`$ by the common progression box. Since $`|E|\le N^d`$, there are $`\gg N^d`$ choices of $`z`$ with $`|F_z|\gg N^m`$. Keep those choices with a fixed positive lower bound on $`|F_z|/N^m`$.

Suppose first $`m>0`$. Choose a fixed rational linear map $`R:\mathbb Q^d\to\mathbb Q^m`$ with $`RT=I_m`$. In dimension $`m`$ take the pattern $`\{RM:M\in P\}`$. Each $`F_z`$ is contained in the power of $`A-A`$ appearing in [the scale construction](scales.md#1-a-common-set-of-speeds), so its index preimage satisfies (2) there with zero translation. The construction uses only this dense portion of a box, allowing $`|F_z|`$ to be a fixed multiple of $`N^m`$. Hence for each such $`z`$ it gives $`\gg N^{m+r}`$ copies

```math
a+RM y\in F_z\qquad(M\in P)
```

with all the prescribed scale conditions. These lower bounds hold uniformly over the retained $`z`$ on the sequence. Otherwise pass to a subsequence selecting one violating $`z`$ at each $`N`$ and apply the construction to those sets. Use [the uniform color and exponent](scales.md#6-one-color-and-exponent-before-choosing-the-points) throughout, as explained in [the height chapter](energy.md#3-heights-and-quantifiers).

Since $`My\in W`$ we have $`TRMy=My`$. Thus $`x=z+T a`$ and $`y`$ give a copy in $`E`$. Sum over $`z`$ with this common exponent and color. Any output $`(x,y)`$ occurs at most $`|(A-A)^m|=O(N^m)`$ times, as $`a`$ determines $`z`$. This yields $`\gg N^{d+r}`$ distinct outputs.

When $`m=0`$, the energy is $`|E|`$ and every $`My`$ vanishes. To get $`\gg N^r`$ scale vectors with the same refinements, use the same uniform choice in dimension one with the singleton pattern $`\{0\}`$ and point set $`A`$. The latter satisfies its box hypothesis, and the $`\gg N^{1+r}`$ copies use at most $`N`$ anchors. Every resulting scale vector works at every point of $`E`$.

## 4. Heights after restoring the original scale

Suppose $`E`$ is taken inside the power of the original list, and write $`g_0`$ for the multiplier restoring that list's scale. As in [the original-coordinate argument](energy.md#3-heights-and-quantifiers), the powered scales after restoration lie in a fixed polynomial window multiplied by $`g_0`$. For a coordinate $`i`$ with nonzero projection of $`W`$ we show that all the restored values of this coordinate, in all copies constructed in §3, lie in a bounded number of translates of such windows.

Fix a positive integer $`D_0`$ clearing the denominators of $`T`$, put $`g'=g_0/D_0`$, and choose a fixed $`C_1`$ so large that $`D_0 T a`$ has all coordinates bounded by $`N^{C_1}`$ for $`a\in(A-A)^m`$ in divided coordinates. This is possible by polynomial height. For each retained $`z`$ every restored value of the coordinate from $`z+T F_z`$ belongs to

```math
V\cap\big(g_0 z_i+g'[-N^{C_1},N^{C_1}]_{\mathbb Z}\big).
```

Each such intersection has size $`\gg N`$. Indeed the $`i`$-th row of $`T`$ is nonzero, so a prescribed value of this coordinate has $`O(N^{m-1})`$ preimages in $`(A-A)^m`$, by solving for one entry. Use $`|F_z|\gg N^m`$.

Select a maximal disjoint family of the displayed intersections. It has bounded size since $`|V|\le N`$. Every other window meets one of these on $`V`$, so it lies in a selected window enlarged by a factor of three, using the same step $`g'`$. Split each enlargement by the residue of the integer parameter modulo $`D_0`$. This gives a bounded number of translates with step $`g_0`$ as required. By (4) and the argument following it in [the height chapter](energy.md#3-heights-and-quantifiers), each has $`o(N^2)`$ small-height pairs with the full original list.

Every forbidden pair of values at two nonproportional forms removes at most $`N^{d+r-2}`$ outputs, by completing the forms to a basis with coordinate projections as in that chapter. All the requested height exclusions thus remove $`o(N^{d+r})`$ outputs. Even when neither form has a height restriction, equal values at distinct forms remove at most $`N^{d+r-1}`$ outputs per pair, by completing the nonzero difference of the forms to a basis in the same way. All scale conditions persist after restoration and addition of the remaining competitors. This gives the desired contradiction to a sequence of failures and proves the theorem.
