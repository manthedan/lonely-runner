# THM_TWO_INCREMENTS

AI-assisted proof for independent review.

**Step 1 [OBJ_TWO_INCREMENTS].** Use colors modulo $`q\ge4`$. The width of a coloring of $`\mathbb Z`$ is the smallest cardinality of a cyclic interval containing all unit increments. Assume the increments belong to $`\{a,a+s\}`$ with $`(a,s,q)=1`$. Then a permutation of the colors achieves width at most

```math
\min\{1+(s,q),\,1+12\lceil q^{1/4}\rceil\}.
```

The order in $`q`$ is sharp even allowing arbitrary proper recoloring at the same period in Step 8 below.

**Step 2 [1].** Put $`g=(s,q),d=q/g`$. A unit multiplier modulo $`q`$ sends $`s`$ to $`g`$ by lifting the inverse of $`s/g`$ modulo $`d`$ to be a unit also at every prime of $`q`$ outside $`d`$. This proves the first bound. If $`g=q`$ the width is one, so assume $`q^{1/4}<g<q`$. Express each color uniquely as

```math
ia+js,\qquad 0\le i<g,\quad 0\le j<d.
```

Indeed $`a`$ generates modulo $`g`$, and $`s`$ generates its kernel in the reduction of colors. An edge of unit time increases $`i`$ by one cyclically. Its $`j`$-increment is zero or one, plus $`c`$ on wrapping $`i`$, where $`ga=cs\bmod q`$.

**Step 3 [2].** Put $`R=\lceil\sqrt{d/g}\rceil\le\lceil q^{1/4}\rceil`$. By two of $`0,c,\ldots,Rc`$ modulo $`d`$ lying in one of $`R`$ equal subintervals there are $`1\le r\le R`$ and $`C\equiv rc\bmod d`$ with $`|C|\le d/R`$. Write $`h=(r,d)`$ and permute the positions of layer $`i`$ via

```math
P_i(j)=rj+\lfloor j/(d/h)\rfloor+\lfloor iC/g\rfloor\bmod d.
```

The middle summand indexes each fiber of multiplication by $`r`$ injectively, using distinct residues modulo $`h`$. The circular distance of positions across any edge is at most

```math
r+(h-1)+\lceil |C|/g\rceil\le3R,
```

also on wrapping, since the additional $`rc`$ then completes the change to $`\lfloor gC/g\rfloor`$.

**Step 4 [3].** Let $`B`$ list the even positions of $`[0,d-1]`$ in increasing order and then the odd positions in decreasing order, indexed from zero. Consecutive entries, including the last and first, differ by at most two. Give $`(i,j)`$ color $`di+B(P_i(j))`$. All unit increments now lie in $`d+[-6R,6R]`$ modulo $`q`$ by Step 3. This proves Step 1.

**Step 5 [1, OBJ_PAIRED_RESIDUES].** For a finite set $`V`$ of positive integers assume that some real $`t`$ and odd integer $`s`$ satisfy

```math
\min_{v\in V,\ j\in\{0,s,-s\}}\|vt-j/(2q)\|\ge1/(2q).
```

Define $`C(2i)=i`$, $`C(2i+1)=i+a`$, $`a=(1-s)/2`$, with colors modulo $`q`$. Its only repeated-color pairs modulo $`2q`$ are $`\{2i,2i+s\}`$. Thus $`n\mapsto C(\lfloor 2qnt\rfloor)`$ is proper for distances in $`V`$. Indeed each speed step before $`C`$ is a rounding of $`2qvt`$ differing by strictly less than one, excluding $`0,s,-s\bmod 2q`$.

**Step 6 [5].** Unit increments before $`C`$ are among two consecutive integers. Since $`C`$ has alternating increments $`a,1-a`$, the resulting increments lie in a translate of $`\{0,a,1-a\}`$ or its negative. This omits at least one residue for every $`q\ge4`$. It also gives width at most $`1+6\lceil\sqrt q\rceil`$ after relabeling. Choose $`1\le r\le\lceil\sqrt q\rceil`$ with $`ra`$ of circular norm at most $`\lceil\sqrt q\rceil`$ modulo $`q`$, as in Step 3. Relabel by $`x\mapsto rx+\lfloor x/(q/h)\rfloor\bmod q`$ with $`h=(r,q)`$ and $`0\le x<q`$. This is bijective as before. The floor correction changes any increment by at most $`h-1`$, and $`r(1-a)`$ has circular norm at most $`2\lceil\sqrt q\rceil`$.

**Step 7 [1,5–6, THM_W13A_PALETTE].** For $`|V|=q-1`$, OPEN_W14C_UNIVERSAL_RUNG therefore has a positive answer whenever no speed is divisible by $`2q`$. Indeed if at least $`q/2`$ speeds are odd, [the two-strand palette](../claims.jsonl) applies with $`b=2`$. Otherwise some odd residue $`s\bmod2q`$ is absent among $`\pm V`$, giving Step 5 with $`t=1/(2q)`$. In this case the coloring itself is $`C`$, with Step 1 applicable since $`2a+s=1`$. If $`(s,q)=1`$, the time $`s^{-1}/(2q)`$ using the inverse modulo $`2q`$ clears $`1/q`$.

More generally any failure forces the following simultaneous condition at every $`t`$ with $`\min_{v\in V}\|vt\|\ge1/(2q)`$. The open intervals of radius $`1/(2q)`$ about $`\pm vt`$ cover every **odd** grid point $`s/(2q)`$.

**Step 8 [1,5]. Sharpness.** For each odd $`g\ge3`$ put

```math
q=g^4,\quad d=g^3,\quad b=2g^2+g+2,\quad
s=g(b^{-1}\bmod 2d),\qquad s_0=\min(s,2q-s).
```

The inverse exists since $`b`$ is odd and coprime to $`g`$. Take

```math
V=\big(\{2,\ldots,q\}\setminus\{s_0\}\big)\cup\{2q-1\}.
```

Here $`s_0`$ is odd with $`1<s_0<q`$. Step 5 supplies the alternating word $`C`$. Yet every proper $`q`$-coloring with period $`2q`$ has width at least $`1+g/5`$. This is a restriction on the period. The time $`1/(q+2)`$ clears $`1/q`$, giving an unrestricted binary word by rounding.

**Step 9 [8].** The forbidden signed residues modulo $`2q`$ are exactly the nonzero residues except $`\pm s`$. Thus each color class has size at most two, since the allowed edges within a color are $`g`$ cycles of length $`2d>3`$. Each color is therefore one pair in a perfect matching of these cycles. In layer $`i`$ modulo $`g`$, $`0\le i<g`$, the pairs can be indexed by $`j\bmod d`$ as

```math
\{i+s(2j+e_i),\,i+s(2j+e_i+1)\},\qquad e_i\in\{0,1\}
```

with one choice of $`e_i`$ throughout each layer.

**Step 10 [9].** Unit transitions between successive layers send $`j`$ to $`j+\lfloor z_i/2\rfloor`$, also to one more when $`z_i`$ is odd, where

```math
z_i=e_i-e_{i+1\bmod g}+b1_{i=g-1}.
```

Indeed the layer wrap adds $`g=sb\bmod2q`$. The number $`r`$ of odd $`z_i`$ is odd and positive since their sum is $`b`$. Start in a layer just after such a transition. One round of lower choices on the graph of pairs gives $`j\mapsto j+c`$ with

```math
c=(b-r)/2\in[g^2+1,g^2+(g+1)/2].
```

Changing only the last choice also gives $`j\mapsto j+c+1`$. These are paths of unit-color transitions. At each step we can use either representative of a pair since both have identical color.

**Step 11 [10].** Suppose all increments lie in a cyclic interval $`[A,A+w]`$ with $`w<g`$. In the starting layer let $`F(j)`$ be the color of pair $`j`$. By comparing the last transitions, $`F(j+1)-F(j)`$ lifts to an integer of absolute value at most $`w`$ for every $`j`$. These lifts sum to zero since their sum is divisible by $`q`$ and $`dw<q`$. Hence $`F`$ admits a periodic integral lift $`f`$ with those differences.

Each $`f(j+c)-f(j)`$ is in $`[-cw,cw]`$ and in $`[gA,gA+gw]`$ modulo $`q`$ by the lower path. Since $`(2c+g)w<q`$ for $`g\ge3`$, just one translate of the latter interval can occur. The differences have mean zero, so they are bounded by $`gw`$ in absolute value.

**Step 12 [11].** For $`0\le j<d`$ divide by $`c`$ to write $`j=\ell c+h`$ with $`0\le \ell\le g-1`$ and $`0\le h<c`$. Thus

```math
|f(j)-f(0)|\le((g-1)g+c-1)w\le2g^2w.
```

There are $`d=g^3`$ distinct integers $`f(j)`$. Consequently $`w\ge(g^3-1)/(4g^2)>g/5`$, proving Step 8, with upper width $`g+1`$ by Step 2.

**Step 13 [checks].** The replay verifies 37,908 generating pairs up to 51 colors including 6,138 requiring the layer formula, tests the real substitution on the shared canonical sets and checks all perfect matching choices in the sharp families through $`g=9`$. The arithmetic lift bounds are tested for all odd $`g`$ from 3 to 31.
