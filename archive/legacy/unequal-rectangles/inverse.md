# Product rectangles with one short increment

[Main statements](README.md) · [Mixed coordinates](cycles.md)

## 1. The count

Fix $`\delta>0`$. Suppose $`N,D\to\infty`$, $`D=N^{o(1)}`$, and

```math
N^\delta\le H\le N,\qquad V=N/H,\qquad P=H/D,\qquad
\max_{1\le j\le N^{10}}\tau(j)\le D^{o(1)}.
```

Here $`\tau`$ counts positive divisors. In $`\lesssim,\gtrsim,\asymp_*`$ we allow only factors $`D^{o(1)}`$, respectively for upper, lower and two-sided comparisons. All losses are uniform. Take coprime positive integers $`b,c`$ with $`b\asymp_* H`$ and $`1\le c\le H`$. Let $`Z`$ consist of $`\lesssim N`$ different positive integers satisfying

```math
z\asymp_* NH,\qquad (z,bc)\lesssim1.
```

Parentheses on two integers denote their gcd. Take a set $`W`$ of products

```math
w=f p z,\qquad f\lesssim D,\quad p\lesssim P,\quad
z\in Z,\quad (w,bc)\lesssim1,
\tag{1}
```

where $`f,p`$ are positive integers. There is no primality requirement in this inverse theorem.

**Theorem.** Suppose for some $`R\ge1`$ with $`R\lesssim1`$ there are $`\gtrsim N^3H`$ integer triples satisfying

```math
t,\quad t+b x,\quad t+c y,\quad t+b x+c y\in W,
  \qquad |y|\le R NH. \tag{2}
```

Then for some positive integer $`g`$,

```math
\#\{z\in Z:g\mid z,\ z/g\le N^{1+o(1)}\}
  \ge N^{1-o(1)}. \tag{3}
```

In (3) we allow ordinary subpowers of $`N`$.

The important feature of (2) is the restriction on the increment $`c y`$. At $`c=1`$ its divisibility gives no information. We use location on the real line in addition to congruences. This will replace part or all of one modulus in the [argument for comparable moduli](../interior-lifts/inverse.md).

Here are two useful bounds. The set $`W`$ has size $`\lesssim NH`$ and each class modulo $`b`$ contains $`\lesssim N`$ products. Also, in any interval of length $`\lesssim NHc`$, each class modulo $`c`$ contains $`\lesssim N`$ products. For fixed $`z`$ the multiplier $`m=fp\lesssim H`$ is specified modulo $`b/(z,b)`$ in the first count. In the second it is specified modulo $`c/(z,c)`$ inside an interval of length $`\lesssim c`$. Both leave $`\lesssim1`$ choices. This also proves the upper bound $`\lesssim N^3 H`$ in (2) by fixing one corner and its two adjacent corners. The same estimate holds starting at any corner.

We can henceforth require $`w\asymp_* NH^2`$ on $`W`$. Indeed deleting products $`w<NH^2/K`$ costs $`\lesssim NH/K`$ products by (1) and the lower bound on $`z`$. Use the preceding bounds and choose a sufficiently large $`K=D^{o(1)}`$.

## 2. Local multiplicity

Partition the real line into half-open intervals of length $`U=R NHc`$, indexed by consecutive integers. Call these bins. A cell consists of a bin and one residue class modulo $`bc`$. We claim that one can keep a subset of $`W`$ with $`\gtrsim N^3 H`$ triples (2) in which each cell has $`\lesssim V`$ elements.

First arrange that all occupied cells have sizes in a single dyadic range $`[d,2d)`$. To justify this when corners are in different bins, color the products according to dyadic occupancy. There are $`O(\log N)\lesssim1`$ colors by the divisor hypothesis. Fix four colors retaining $`\gtrsim N^3 H`$ triples. For the mixed count, sum over $`x`$ and $`t\bmod c`$. The admissible starts of the two horizontal sides have bin indices differing by at most one. If their respective counts in bin $`i`$ are $`a_i,b_i`$, use

```math
\sum_{|i-j|\le1}a_i b_j
  \le 3\Big(\sum a_i^2\sum b_i^2\Big)^{1/2}.
```

A further Cauchy inequality over $`x,t\bmod c`$ bounds the count by three times the geometric mean of the two counts with the two horizontal colors repeated at both heights and the same restriction on $`y`$. On each such count fix $`y,t\bmod b`$. The two vertical sides now range independently, and Cauchy gives the geometric mean of the corresponding single-color counts. Thus some one color retains $`\gtrsim N^3 H`$ triples. Keep all the products of that color.

For $`t\in W`$ put

```math
X_t=\{x:t+bx\in W\},\quad
Y_t=\{y:|y|\le R NH,\ t+cy\in W\}.
```

Both cardinalities are $`\lesssim N`$. Partition $`X_t`$ by the residue of $`x\bmod c`$ and the bin of $`t+bx`$. These are precisely the occupied cells in this slice, so each class has size between $`d`$ and $`2d`$ and there are $`\lesssim N/d`$ classes. The elements of $`Y_t`$ have $`\lesssim N/d`$ residues modulo $`b`$, each of multiplicity $`O(d)`$. Indeed the slice meets at most three bins, and even their full intersection with $`W`$ in the residue of $`t\bmod c`$ contains $`\lesssim N`$ products.

Suppose for contradiction that $`d\ge V D^\epsilon`$ on a subsequence for some fixed $`\epsilon>0`$. Count pairs of rectangles with the same $`t,y`$ and with $`x_1,x_2`$ in the same class of $`X_t`$. Write $`w_i=t+b x_i+c y`$. There are $`\gtrsim N^3 H d`$ such pairs. Indeed the original count is distributed among $`\lesssim N^3H/d`$ choices of $`t,y`$ and class, so sum the squared counts. Discard the diagonal at cost $`\lesssim N^3H`$. Each $`w_1,w_2`$ has $`\lesssim N^2`$ preimages, since $`w_1-cy,w_1-bx_1\in W`$ give $`\lesssim N`$ choices of each of $`y,x_1`$, then determine $`t,x_2`$.

Fix one representation $`w=m z`$ at each product. Given $`z_1,z_2`$, the possible multiplier pairs satisfy

```math
m_1 z_1\equiv m_2 z_2\pmod{bc},\qquad
|m_1 z_1-m_2 z_2|\le U,\qquad 1\le m_i\lesssim H.
```

The lattice of the congruence has covolume $`bc/(bc,z_1,z_2)\gtrsim Hc`$, and the body given by the two inequalities has area $`\lesssim Hc`$, also after including the origin in its convex hull. If the points span the plane there are $`\lesssim1`$ of them, by triangulation and the lattice area bound. In rank one, at most $`L`$ positive multiplier pairs have gcd below $`L`$, by counting multiples of the primitive direction.

It follows that we can retain $`\gtrsim N^3 H d`$ pairs of rectangles with $`g=(m_1,m_2)\gtrsim d/V`$. Indeed take $`L=d/(VK)`$ for sufficiently large $`K=D^{o(1)}`$. The loss is $`\lesssim N^4(1+L)`$ by the preimage bound. Fix a $`t`$ retaining $`\gtrsim N^2 d`$ pairs, and abbreviate $`X=X_t,Y=Y_t`$.

## 3. A common divisor of the multipliers

Given $`x_1,x_2`$, the divisor $`g`$ divides $`b(x_1-x_2)\ne0`$, so it has $`\lesssim1`$ choices. Each fixes $`y`$ modulo $`g/(g,c)`$ by $`t+b x_1+cy\equiv0\bmod g`$. Keep just those choices whose class contains $`\gtrsim N`$ elements of $`Y`$. This retains $`\gtrsim N^2d`$ tuples for a sufficiently low such threshold since there are $`\lesssim Nd`$ pairs $`x_1,x_2`$. Each retained divisor therefore gives $`\gtrsim N^2`$ ordered pairs $`y\ne y'`$ in $`Y`$ with $`g\mid c(y-y')`$. Each pair allows $`\lesssim1`$ divisors. Thus there are $`\lesssim1`$ possibilities for $`g`$ altogether. Fix one retaining $`\gtrsim N^2 d`$ tuples.

Each value $`w_1`$ specifies $`x_1\bmod c`$ and the bin of $`t+bx_1`$ up to at most three choices since $`|cy|\le U`$. This leaves $`O(d)`$ choices for $`x_1`$, determining $`y`$, and $`O(d)`$ choices for $`x_2`$. Thus we have $`\gtrsim N^2/d`$ different products $`w_1=g n z`$, subject to

```math
n\lesssim H/g,\quad
w_1\bmod b\in S_b,\qquad
(w_1\bmod c,\lfloor w_1/U\rfloor)\in S_c,\qquad
|S_b|,|S_c|\lesssim N/d.
```

Indeed $`S_b`$ comes from the residues of $`Y`$, and $`S_c`$ from the classes of $`X`$ and their adjacent bins. Counting $`(n,z)`$ gives $`g\lesssim d/V`$ too. Set $`M=N/d`$, so $`g\asymp_* H/M`$ and $`M\le H D^{-\epsilon}`$. The lower bound on the products gives $`n\asymp_* M`$.

## 4. Combining residues with real location

There are $`\gtrsim NM`$ pairs $`(n,z)`$ in the last display. Each $`n`$ allows $`\lesssim M^2 V`$ labels. In fact a choice in $`S_b\times S_c`$ fixes $`z`$ modulo $`bc/(bc,gn)\gtrsim Hc`$ and in an interval of length $`U/(gn)\lesssim Nc`$. Hence $`M\gtrsim\sqrt H`$.

Take $`\gtrsim N`$ labels $`z`$ with $`\gtrsim M`$ partners $`n`$ apiece. For each such $`z`$, its achieved residues in $`S_b`$ and its achieved pairs in $`S_c`$ both number $`\gtrsim M`$. Indeed a fixed value in either has $`\lesssim1`$ preimages among the $`n`$. For $`b`$ use $`b/(b,gz)\gtrsim H`$, and for $`c`$ the modulus $`c/(c,gz)\gtrsim c`$ with an interval of length $`U/(gz)\lesssim c/g`$. Form the Cartesian product of these two attained sets, allowing different multipliers on the two sides. It has size $`\gtrsim M^2`$ in an ambient set of size $`\lesssim M^2`$. Cauchy on the numbers of labels at each ambient point gives $`\gtrsim N^2`$ pairs $`z,z'`$ with intersection of size $`\gtrsim M^2`$. In particular the intersection on each side has size $`\gtrsim M`$.

Thus for each such pair there are $`\gtrsim M`$ different solutions $`n,n'\asymp_* M`$ from the attained products in each of the two systems

```math
\begin{aligned}
  gnz&\equiv gn'z'\pmod b,\\
  gnz&\equiv gn'z'\pmod c,\qquad
    |gnz-gn'z'|\le U.
\end{aligned}
```

In both systems the solutions have rank one. In the first, the area bound is $`\lesssim M^2`$ and the lattice covolume is $`\gtrsim H`$. In the second, the width in $`n'`$ at given $`n`$ is at most $`2U/(gz')\lesssim Mc/H`$ and the covolume is $`\gtrsim c`$. Both estimates include the origin within the bounding body. Rank two would therefore give only $`\lesssim1+M^2/H`$ solutions, too few by the two bounds on $`M`$.

The primitive directions have coordinates $`\lesssim1`$ by counting multiples. Dividing out $`g`$ and the multiple of that direction in one solution preserves the congruence modulo a divisor of the modulus with quotient $`\lesssim1`$, since $`(gn,bc)\lesssim1`$. For fixed $`z`$ the directions and the lost divisors thus restrict $`z'`$ to $`\lesssim1`$ classes modulo $`bc`$. In the second system, for fixed direction the real inequality also restricts $`z'`$ to an interval of length $`\lesssim Nc`$, since $`gn'\asymp_* H`$. Consequently there are $`\lesssim V`$ choices of $`z'`$. This contradicts the pair count because $`N/V=H\ge N^\delta`$. This proves the local multiplicity claim.

## 5. Completion

We now work with the single color of §2, for which $`d\lesssim V`$. Choose $`t`$ giving $`\gtrsim N^2`$ triples in (2). On $`X=X_t`$ and $`Y=Y_t`$ put an edge when

```math
t+b x+c y=f p z\in W. \tag{4}
```

Keep one representation per product. Every product has $`\lesssim V`$ preimages by edges since it specifies $`x`$ modulo $`c`$, and $`t+bx`$ within three bins, then $`y`$ given $`x`$. Prune vertices of degree below $`N/K`$ with $`K=D^{o(1)}`$ sufficiently large to retain $`\gtrsim N^2`$ edges. Denote the remaining sets again by $`X,Y`$.

The [cycle argument](cycles.md) shows that on one side there are $`N^{1-o(1)}`$ elements in a translated progression of length $`N^{1+o(1)}`$. Suppose this is $`X`$. Retain those elements and their edges. Map to pairs $`(z,y)`$. For fixed $`z,y`$, $`m=f p`$ is specified modulo $`b/(b,z)`$, hence has $`\lesssim1`$ choices, each fixing $`x`$. In the other case map to $`(z,x)`$. Now $`m`$ is specified modulo $`c/(c,z)`$ within an interval of length at most $`2U/z\lesssim c`$, again giving $`\lesssim1`$ choices.

Thus in either case we have $`N^{2-o(1)}`$ different pairs by the degree pruning. The [return to the labels](../interior-lifts/inverse.md#7-returning-to-the-labels) now applies verbatim with the step on the progression side, $`b`$ or $`c`$, respectively. In detail, $`N^{2-o(1)}`$ pairs $`z,z'`$ have $`N^{1-o(1)}`$ common neighbors by Cauchy and the size bounds. If $`a`$ is the positive progression step and $`l`$ is $`b`$ or $`c`$, they give at least $`H N^{-o(1)}`$ different triples

```math
mz-m'z'=la j,\qquad
1\le m,m'\lesssim H,\qquad |j|\le N^{1+o(1)}
```

since a fixed product has $`\lesssim V`$ preimages. In rank one there are at most $`V N^{o(1)}`$ such partners $`z'`$ per $`z`$ by counting primitive directions. In rank two the bounding area is $`H N^{1+o(1)}`$, so the length of the primitive normal is at most $`N^{1+o(1)}`$ by triangulation. Thus $`\max(z,z')/(z,z')\le N^{1+o(1)}`$ on $`N^{2-o(1)}`$ pairs. Fix $`z`$ and then its gcd with $`z'`$ using the divisor bound. This proves (3).
