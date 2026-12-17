# One common difference for the three-point rows

This strengthens the second branch of [the frequency dichotomy](spectrum.md). The [checker](cycles.py) uses only Python's standard library and [rows.py](rows.py).

## 1. Statement

Use the hypotheses and notation of [the dichotomy](spectrum.md), in particular $`n=7h`$, $`7\nmid h`$, $`A=-A`$ of density at least $`1/3`$, and all prime divisors one modulo three. For the second branch $`d_6<1/13`$ we have

* $`d_4<3\cdot10^{-7}`$,
* the fraction of positions with a three-element row which is not an arithmetic progression is less than $`3\cdot10^{-5}`$,
* some $`a\in\{1,2,3\}`$ is the common difference up to sign for every three-term progression row except on a set of positions of density less than $`2\cdot10^{-11}`$.

These are absolute densities in $`H=\mathbf Z/h`$. In particular $`d_3\ge1/3-1.2\cdot10^{-6}`$. Also $`d_3\le1/3+11/39=8/13`$ by (3) of the dichotomy and its bound $`C\le22/39`$. Thus

```math
d_1+d_2\ge 7/3-8/13-1.2\cdot10^{-6},
  \qquad d_2>0.7179.
```

The same conclusions hold for the limiting densities under the [sequential hypotheses](spectrum.md#6-the-sequential-version), after passing to a subsequence so that the common difference is fixed.

## 2. Cyclic translations

For a fixed $`x\in H`$ let

```math
G_x=\{v\in H:\gcd(v,x,h)=1\},\qquad
\rho_x=\mu(G_x),\qquad \gamma_x=1-\rho_x.
```

Translation by $`x`$ permutes $`G_x`$. For any $`B\subseteq B_x`$, let the directed graph on the subsets of $`\mathbf Z/7`$ have edges $`U\to V`$ just when

```math
V\cap\{i+j:i\in B,\ j\in U,\ (i,j)\ne(0,0)\}=\varnothing.
```

As $`v`$ moves through one cycle in $`G_x`$, its rows $`B_v`$ follow a closed walk. The table gives upper bounds $`L`$ on the average of $`\min(|U|,K)`$ along any such walk.

| Condition on $`B`$ | $`K`$ | $`L`$ |
| --- | --- | --- |
| $`\vert B\vert=6`$ | $`3`$ | $`3/2`$ |
| $`\vert B\vert=5`$ | $`4`$ | $`2`$ |
| $`\vert B\vert=4`$ | $`11/3`$ | $`23/11`$ |
| $`\vert B\vert=4`$ | $`3`$ | $`23/11`$ |
| Three elements, no arithmetic progression | $`3`$ | $`15/7`$ |

In the first two rows consecutive nonempty sets have size sum at most $`9-|B|`$ by Cauchy–Davenport. With the stated cap the same holds if one is empty. For each remaining row the function `potentials` in [the checker](cycles.py) verifies all choices of $`B`$. Specifically it finds a function $`P`$ with

```math
P(V)-P(U)\ge\min(|U|,K)-L\qquad(U\to V).
```

The proof is by summing these inequalities. The checker starts the potential at zero, raises values as needed, and tests every edge at the end with integer arithmetic.

Averaging over all positions, using the trivial cap outside $`G_x`$, gives

```math
\mathbb E_v\min(|B_v|,K)\le L\rho_x+K(1-\rho_x). \tag{1}
```

## 3. Applying the moment bounds

Write $`a=d_4,b=d_5,c=d_6`$ temporarily. By symmetry and (3) of the dichotomy, $`a\le1/3`$. Also $`c\le b\le g_4<1/13`$ there. The row count gives

```math
\begin{aligned}
  \mathbb E\min(|B_v|,4)&\ge7/3-b-2c,\\
  \mathbb E\min(|B_v|,11/3)&\ge7/3-a/3-b-2c,\\
  \mathbb E\min(|B_v|,3)&\ge7/3-a-b-2c.
\end{aligned}
```

Use the [moment estimate](rank.md#4-counting-the-rare-positions) $`\Pr(\rho_x\le p)\le F(p)`$ for a single factor seven. At any row of the table in §2 substitute the corresponding lower bound $`M_*`$ from this display into (1), obtaining $`p=(K-M_*)/(K-L)`$. The density of positions $`x`$ meeting the condition in the table, including those with $`B`$ as a subset of their row, is at most $`F(p)`$.

Use the five rows of the table in succession as specified below. Each column gives the row number and the newly proved upper bound. Always use $`c\le b\le a`$ after updating.

```math
\begin{array}{c|ccccccccc}
  \text{row}&1&2&1&2&3&2&3&4&4\\
  \text{quantity}&c&b&c&b&a&b&a&a&a\\
  \text{bound}&.0008&.016&10^{-6}&.003&.125&.002&.022&10^{-5}&3\cdot10^{-7}
\end{array}
```

The last row of §2 now gives the bound $`3\cdot10^{-5}`$ on positions with a nonprogression three-element row. All these computations are checked by `tail`.

## 4. The choice of common difference

Write $`b_0=1-d_1,\ \delta=1-d_2`$, let $`D`$ be the density of three-element progression rows, and set $`\epsilon=4\cdot10^{-5}`$. From §3 and the mass lower bound,

```math
D\ge1/3+b_0+\delta-\epsilon.
```

Let $`u`$ be the density of rows of the form $`\{0,j,2j\}`$ with $`j\ne0`$. The sign deletion proving (3) of the dichotomy gives $`u\ge2(d_3-1/3)\ge2(b_0+\delta-4d_4)`$. The density $`l`$ of rows contained in $`\{0\}`$ therefore satisfies

```math
l\le\min(\delta,b_0+C-u)\le
  \min(\delta,C-2\delta-b_0+8d_4).
```

In particular $`2l-\delta\le(C+8d_4)/3`$.

Any two three-term progressions modulo seven with different common differences up to sign have sumset all of $`\mathbf Z/7`$. This is immediate by using $`\{0,1,2\}`$ as the first and difference two or three for the second. Choose a progression row over $`x`$ with $`\gamma_x<0.05`$, possible since $`F(0.95)<1/3-\epsilon`$. Write $`a`$ for its common difference up to sign. Every other progression direction gives a row over $`v`$ with either $`v\notin G_x`$ or $`B_{x+v}\subseteq\{0\}`$. The total density $`P`$ of progression rows of directions different from $`a`$ is therefore at most $`\gamma_x+l`$.

For any position $`y`$ of a different progression direction, the same argument with $`y`$ as marker gives $`D-P\le\gamma_y+l`$. Thus

```math
\gamma_y\ge D-2l-\gamma_x
  \ge1/3-22/117-0.05-3\epsilon>0.094.
```

It follows that $`P\le F(0.906)<0.061`$. Now the sharper estimate $`\gamma_y\ge D-l-P\ge1/3-\epsilon-P`$ gives $`P\le F(2/3+\epsilon+P)`$. Two substitutions give first $`P<10^{-6}`$ and then $`P<2\cdot10^{-11}`$.

For the sequential version all moment bounds hold with an additional $`o(1)`$ in the input. Indeed the contribution to $`\gamma_x`$ from primes two modulo three has mean at most the sum of their reciprocal squares, which tends to zero. Alternatively use all primes from thirteen on directly as in the checker. All displayed numerical checks have strict margins, so the proof passes to limiting densities.
