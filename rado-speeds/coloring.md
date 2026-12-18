# A finite list of coefficient vectors

[Main results and proof index](README.md)

## 1. The required rank

Use the matrix $`A`$, partition $`I_1,\ldots,I_t`$ and nullity $`r`$ of [the theorem](README.md#1-the-alternative). For any fixed number $`u\ge1`$ of colors there are an integer $`R`$ and a finite set $`\mathcal V\subset\mathbb Z^R\setminus\{0\}`$ with the following property. Every $`u`$-coloring of $`\mathcal V`$ gives a monochromatic list $`w_1,\ldots,w_s\in\mathcal V`$ such that the matrix $`W`$ with these rows satisfies

```math
A W=0,\qquad \operatorname{rank}_{\mathbb Q} W=r.
```

Equivalent positions have identical rows. Any two rows in inequivalent positions are linearly independent.

To see the linear algebra, for each block $`I_i`$ choose a vector of $`\ker_{\mathbb Q} A`$ that is one on $`I_i`$, zero on later blocks, and arbitrary on earlier blocks subject to the equations. This is possible by the columns condition. These $`t`$ vectors are independent by considering the last block with a nonzero coefficient. Extend them to a basis of the kernel. Form a matrix $`D`$ with these $`r`$ basis columns and multiply by a common positive denominator $`c`$, so all entries are integral. The first nonzero entry of each row of $`D`$ is $`c`$. Each later entry belongs to $`[-p,p]`$ for some fixed positive integer $`p`$.

Equal rows correspond exactly to equivalent positions. Two proportional rows must be equal since each has first nonzero entry $`c`$. Thus it suffices to find independent vectors $`x_1,\ldots,x_r`$ such that all the vectors

```math
c x_i+\sum_{j>i} a_j x_j,\qquad
a_j\in\{-p,\ldots,p\},\qquad 1\le i\le r \tag{1}
```

belong to the list and have one color. Indeed take $`W`$ to be $`D`$ times the matrix with rows $`x_i`$. The expressions (1) are the vector form of [Deuber's sets](https://arxiv.org/pdf/1904.07581#page=4).

## 2. A word lemma

We include a finite proof. For a finite nonempty alphabet $`E`$ and any number of colors, every coloring of all words of sufficiently large fixed length admits a monochromatic combinatorial line. There is a nonempty set of variable positions such that, with the remaining positions fixed, inserting the same symbol at all variable positions gives the same color for every symbol of $`E`$.

First fix two different symbols $`a,b`$. For every $`m`$ there is a length guaranteeing $`m`$ disjoint nonempty variable blocks, with the rest fixed, such that the induced coloring on $`E^m`$ is unchanged by switching $`a`$ and $`b`$ in any one coordinate. For $`m=0`$ there is nothing to prove. For $`m\ge1`$ and $`u`$ colors take a prefix length $`n`$ sufficient for $`m-1`$ with $`u^{|E|}`$ colors. Append a suffix of length $`u^{|E|^n}`$. Consider the suffixes consisting of some number of $`a`$'s followed by $`b`$'s. Two have the same vector of colors over all prefixes. Their differing positions give the last variable block, for which the switch works at every prefix. Color each prefix by the tuple of colors as this variable ranges over $`E`$. The induction hypothesis gives the earlier blocks.

Now induct on alphabet size, starting with one symbol. Choose $`m`$ sufficient for a line on $`E\setminus\{b\}`$ and use the switching construction. Take a line for this smaller alphabet in the induced coloring. Its color persists when the variables in the line change from $`a`$ to $`b`$, one coordinate at a time. This proves the assertion.

We also need a monochromatic space with $`l`$ variable blocks, all choices from $`E`$ independent. Apply the line result to alphabet $`E^l`$, grouping each $`l`$ original positions as a letter. The corresponding positions within the variable letters give the $`l`$ disjoint blocks.

## 3. Independent vectors

For any length $`m`$ we first produce a fixed finite menu of independent rational $`m`$-tuples of vectors in some common dimension. Under any $`u`$-coloring of the nonzero expressions (1) on this menu, now with $`m`$ in place of $`r`$, some tuple gives a color depending only on the leading index $`i`$.

For $`m=1`$ take the vector $`(1)`$. Suppose a menu for $`m-1`$ has been constructed in dimension $`l`$. Take as alphabet $`E`$ all rational coordinate values of sums

```math
\sum_{j=2}^m a_j y_j
```

over all tuples $`(y_2,\ldots,y_m)`$ of this menu and all $`|a_j|\le p`$ integral. In particular $`0\in E`$. Take the length $`n`$ from the last paragraph of §2 for $`l`$ blocks. Use dimension $`1+n`$.

For each specification of $`l`$ variable blocks and fixed letters in the other positions, let $`z\in E^n`$ be the word with zeros on the blocks. Let $`J:\mathbb Q^l\to\mathbb Q^n`$ repeat coordinate $`i`$ in the $`i`$-th variable block and vanish elsewhere. The new menu consists of

```math
x_1=(1,z)/c,\qquad x_j=(0,Jy_j)\quad(2\le j\le m)
```

over these specifications and old tuples. These vectors are independent since $`J`$ is injective and $`x_1`$ alone has a nonzero initial coordinate. Temporarily allow the coloring on all nonzero vectors, extending a coloring of the menu expressions arbitrarily.

Apply §2 to the colors of $`(1,w)`$ for $`w\in E^n`$. Choose the corresponding $`z,J`$. Every leading-index-one expression then has the same color for all the old tuples. Use the induction hypothesis for the coloring pulled back by $`y\mapsto(0,Jy)`$ to choose the old tuple. This completes the induction.

Take $`m=u(r-1)+1`$. Retain $`r`$ indices giving the same color, in their original order. The coefficients at omitted positions can be set to zero in (1), so the retained tuple has the required property. A common positive integer clears denominators for the finite menu, by pulling back the coloring along this scaling. The set of its scaled expressions is the required $`\mathcal V`$.
