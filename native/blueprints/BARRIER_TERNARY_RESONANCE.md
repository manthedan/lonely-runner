# An exact obstruction to corrections by three consecutive residues

[BARRIER_TERNARY_RESONANCE](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_TERNARY_RESONANCE].** For $`m>0`$, $`r\in\mathbb Z`$, $`\gcd(m,r)=1`$, consider maps $`f:\mathbb Z\to\{0,1,2\}`$ satisfying at every $`n`$

```math
f(n+m)\ne f(n),\qquad f(n+r)-f(n)\ne-1,\qquad
f(n+2r+im)-f(n)\ne-2\quad(i=2,3). \tag{1}
```

Such a map exists if and only if

```math
2\mid mr\quad\text{or}\quad3\mid r(r+m). \tag{2}
```

This gives the exact obstruction for the exceptional signed distances in [Ternary Rung](THM_TERNARY_RUNG.md).

**Step 2 [uses 1].** For even $`r`$ take parity. For even $`m`$ write $`n=ir+jm`$ and on even $`i`$ set

```math
f(n)=(j+r\lfloor i/m\rfloor)\bmod2.
```

On odd $`i`$ set $`f(n)=2-f(n+r)`$. Both are invariant under $`(i,j)\mapsto(i+m,j-r)`$, so well-defined. The $`m`$ shift changes the value, the $`r`$ shift can only decrease by two if it decreases at all, and the last two shifts preserve $`i`$ parity, ruling out two to zero.

When $`3\mid r`$ use $`f(n)=n m^{-1}\bmod3`$, and when $`3\mid r+m`$ use $`f(n)=-n m^{-1}\bmod3`$. In both cases $`m`$ is invertible and we take representatives in $`\{0,1,2\}`$. The three changes at $`r,2r+2m,2r+3m`$ are respectively $`0,2,0`$ or $`1,0,2`$ modulo three. This proves sufficiency.

**Step 3 [uses 1].** For necessity take a periodic solution whenever a solution exists. Indeed all constraints have bounded span $`L`$. Find two matching words of length $`L`$ starting more than $`L`$ apart, and repeat the intervening segment from the first start to just before the second. This preserves every allowed word of length $`L+1`$ across the join. The same argument applies to all finite sets of differences used below.

Put $`h=r+m`$. At each $`n`$ let $`a,b,c,d,e`$ denote $`f`$ at offsets $`0,m,h,2h,2h+m`$, respectively. We have

```math
a\ne b,\qquad d\ne e,\qquad b-c\ne1,\qquad 2\notin\{a-d,a-e,b-e\}.
```

Write brackets for indicators. Consider the integer

```math
\begin{aligned}
  D={}&[a=0]-[c=0]+[a=1,c=0]-[c=1,d=0]\\
  &+[de>0]-[ab>0]+[a=1,d=0]-[b=1,e=0].
\end{aligned}
```

The four differences sum to zero over a period by translation through $`h,h,2h,m`$ respectively. Yet $`D\ge0`$ pointwise. Indeed the six choices of $`(a,b)`$ give

```math
\begin{array}{c|l}
  01&1-[c=1,d=0]+[de>0]-[e=0]\\
  02&1-[c=0]+[d\ne0]\\
  10&[de>0]+[d=0]-[c=1,d=0]\\
  12&0\\
  20&1-[c=0]\\
  21&0.
\end{array}
```

The first line uses $`d\ne e`$. Thus $`D`$ vanishes identically.

**Step 4 [uses 3].** Write $`02`$ or $`20`$ for the corresponding ordered pair at $`n,n+m`$. A $`02`$ forces $`c=d=0`$. Hence $`f(n+h+m)=2`$ since its $`m`$-predecessor and $`r`$-successor are both zero. This propagates $`02`$ by $`h`$. A $`20`$ forces $`c=0`$, so $`f(n+r)=2`$ by the $`m`$ and $`r`$ conditions, propagating $`20`$ by $`r`$. On a period both propagations work backwards as well.

Suppose $`02`$ occurs at $`n`$. Read the rows $`(f(n+xh+ym))_{x\in\mathbb Z}`$ for $`y=0,1,\ldots`$. The first two are constant zero and two. The next is one since $`m`$ forbids two and $`2h+m`$ forbids zero. The next is zero since $`m`$ forbids one and the $`r=h-m`$ successor is one. Then the next is two since $`m`$ forbids zero and the $`r`$ successor is zero. These steps repeat. If $`h\ne0`$, row $`|h|`$ is again constant zero by horizontal translation, so $`3\mid h`$. This also holds for $`h=0`$.

**Step 5 [uses 4].** Suppose $`20`$ occurs at $`n`$ but $`02`$ never occurs. Take $`r\ne0`$ since otherwise (2) holds. Now read rows $`(f(n+xr+ym))_{x\in\mathbb Z}`$. Rows zero and one are constant two and zero. Row two is one since $`02`$ is absent. Row three is two by the shift $`2r+3m`$ from row zero and vertical inequality. If row four contains zero, it is all zero by propagation. Otherwise it is all one. Any row of twos followed by ones forces these two rows to repeat forever, since the shifts $`2r+2m`$ and $`2r+3m`$ rule out zero in the next two rows. This contradicts the repeated zero rows at $`1+j|r|`$. Thus the initial pattern $`201`$ repeats, giving $`3\mid r`$.

**Step 6 [uses 4–5].** In the remaining case $`I(n)=[f(n)=1]`$ flips along $`m`$. If $`I`$ is invariant under $`r`$, comparing $`mr`$ by the two steps gives even $`r`$. Otherwise take $`I(n)\ne I(n+r)`$. The same mismatch holds at every $`n+jm`$. The column $`(f(n+jm))_{j\in\mathbb Z}`$ has no two by (1), and contains zero. The next column, translated by $`r`$, has no zero. Any column without zero alternates between one and two. Then the column two steps farther also has no zero since each target has a predecessor two among the last two shifts in (1). Hence all positive odd columns have no zero. Column $`m`$ is the original column up to a vertical translation, so $`m`$ is even. This finishes the equivalence.

**Step 7 [uses THM_TERNARY_RUNG, 1–6].** For a prime $`p\ge61`$ and signed classes $`V_d`$ as in Ternary Rung, consider corrections

```math
s\longmapsto s+d f(s)\pmod p,\qquad d\ne0,\quad f:\mathbb Z\to\{0,1,2\}.
```

The coloring is proper exactly when $`f`$ changes across the multiple $`M`$ of $`p`$, and across each $`v\in V_{id}`$ its change differs from $`-i`$ for $`i=1,2`$. Negating $`d`$ is equivalent by replacing $`f`$ with $`2-f`$, up to adding a constant. If $`V_d=\{v\}`$ and $`V_{2d}=\{2v+2M,2v+3M\}`$, this is (1) on each residue class modulo $`\gcd(v,M)`$ with $`m=M/\gcd(v,M)`$ and $`r=v/\gcd(v,M)`$. Thus (2) is exact here. We next give lists where **no** choice of $`d`$ works.

**Step 8 [uses 3,7].** First suppose the first class contains $`v,v+M`$ and the second contains $`2v+kM,2v+(k+1)M`$. We show $`k\equiv2\bmod3`$ is necessary. Use a period as in Step 3 and count each value by $`N_i`$. From every site draw two arrows of lengths $`v,v+M`$. The targets have different values, as do the two sources of each target, by the $`M`$ shift.

Each one points to a one and a two. Each two points to a zero and a two. Since a target two receives at most one arrow from a two, it receives exactly one. Thus $`N_1\le N_2`$. In the same way, drawing arrows of lengths $`2v+kM,2v+(k+1)M`$ instead, each two points to a one and a two, giving $`N_2\le N_1`$.

Return to the first arrows. Every two receives from one and two, so every zero points to zero and one. Consequently every target $`i`$ receives from the two colors $`i-1,i`$ modulo three. Indeed each color sends one arrow to itself and one to its successor, and the source colors are distinct. In particular the unordered pair at $`s-M,s`$ determines $`f(s+v)`$. No three successive values along $`M`$ have equal ends, since that would give equal neighboring targets. Thus on each such line the values progress with constant increment $`\epsilon=\pm1`$ modulo three. The shift by $`v`$ preserves the progression with value change zero for $`\epsilon=1`$, or one for $`\epsilon=-1`$. Apply the two second-class shifts at a two. In the two orientations their changes modulo three are $`k,k+1`$ or $`2-k,1-k`$. Neither may be one, giving the claim.

**Step 9 [uses 3,7].** A second obstruction applies when $`M=p`$, the first class contains $`v,v+p`$, and the second contains $`2v+p=\pm5`$. There must be a two somewhere, since otherwise a one would have two successor ones, contrary to the $`p`$ shift, and a constant zero also fails. From a two, its two successors at $`v,v+p`$ are a zero and a two, so their common successor at $`2v+p`$ cannot be one. Nor can it be zero by the second-class condition. Thus twos propagate by a signed step of length five. On a period they form entire residue classes modulo five.

Here $`v\ne0\bmod5`$ and $`p\equiv-2v\bmod5`$. Each two class therefore has one neighboring two and one neighboring zero in the cyclic order of step $`v`$, with the latter also an entire class. Take successive two classes $`a,a+v`$. Then $`a-v,a+2v`$ are both zero classes, impossible since their difference $`3v`$ is congruent to $`p`$ modulo five.

**Step 10 [uses 7–9].** Take $`M=p`$, and choose $`\sigma\in\{1,-1\}`$ with $`3\nmid p+5\sigma`$. For $`1\le j\le (p-1)/2`$ use the absolute values of the signed pair

```math
V_j=\{u_j,u_j+p\},\qquad u_j=j-p+t_jp,\quad
t_j=\begin{cases}3&j=1,\\3&j=10,\ \sigma=1,\\-2&j=10,\ \sigma=-1,\\-1&j=20,\ \sigma=-1,\\0&\text{otherwise},\end{cases}
```

except that $`V_5=\{5\}`$. Together with $`p`$ these give $`p-1`$ distinct positive speeds omitting one, primitive since $`5,p`$ occur. Only $`p`$ is a multiple of $`p`$. Extend to all nonzero classes by $`V_{p-j}=-V_j`$ and $`t_{p-j}=-t_j`$.

For $`d=5\sigma`$ use Step 7 with $`r=5\sigma,m=p`$, for which (2) fails. If $`2d=5\sigma`$ modulo $`p`$ take $`d=(p+5\sigma)/2`$, giving $`v=u_d=(5\sigma-p)/2`$ as in Step 9. Both negative choices fail too. In every remaining case represent $`d`$ by $`j\in[1,p-1]`$ and $`2d`$ by $`j'`$. Step 8 applies with

```math
k=(u_{j'}-2u_j)/p=1-\lfloor 2j/p\rfloor+t_{j'}-2t_j.
```

This is zero or one modulo three. Indeed the only exceptions to divisibility by three of $`t_j`$ occur at $`\pm10,\pm20`$ when $`\sigma=-1`$. The predecessor of $`\pm10`$ is excluded, and for $`j=10,20`$ the formula gives $`4,3`$, respectively. Negating $`j`$ replaces $`k`$ by $`1-k`$. This contradicts Step 8.

The example rules out these corrections only. It leaves arbitrary colorings and the unit-increment problem open.

**Step 11 [checks].** The function `verify_ternary_resonance` checks the 56 allowed local patterns in Step 3 with 30 tight, both propagation rules on 1,389 allowed three-column boxes, 4,824 sites in periodic witnesses for Step 2, the five-cycle obstruction, and all 428 nonzero choices of $`d`$ at the first six primes from 61.
