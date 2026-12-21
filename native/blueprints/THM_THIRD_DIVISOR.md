# THM_THIRD_DIVISOR

[THM_THIRD_DIVISOR](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_THREE_ROWS].** Let $`p\ge5`$ be prime. Every set $`V`$ of $`p-1`$ positive integers avoiding multiples of $`3p`$ has a proper $`p`$-coloring of $`\mathbb Z`$ at distances $`V`$ omitting some unit increment. We use colors modulo $`p`$. Assume failure with the least possible maximum speed. Not all speeds are even, since from a solution $`c`$ on $`V/2`$ omitting $`b`$ one may take

```math
C(2j)=c(j),\qquad C(2j+1)=c(j)+a,\qquad 2a\ne b.
```

This omits $`b-a`$. A speed one is impossible since greedy coloring on finite intervals and compactness gives a proper coloring, omitting increment zero.

**Step 2 [uses 1, THM_PAIRED_RESIDUES, THM_W13A_PALETTE].** There is a multiple of $`2p`$ among the speeds. Put $`n=\lfloor p/3\rfloor`$. There are at least $`n`$ multiples of three by the palette test. Write

```math
F=\{v\bmod p:v\in\pm V,\ v\equiv1\bmod3\},\qquad
G=\mathbb F_p\setminus F.
```

Then $`|G|\ge n+1`$. If $`0\in G+G+G`$, take three cyclic positions $`y_i`$ modulo $`p`$ with the corresponding differences $`y_{i+1}-y_i\in G`$. Then $`s-y_{s\bmod3}`$ is proper since no speed is divisible by $`3p`$, and uses at most three increments.

**Step 3 [uses 2].** We detail the elementary sumset argument forcing the remaining mask. For nonempty $`A,B\subset\mathbb F_p`$,

```math
|A+B|\ge\min(p,|A|+|B|-1).
```

Indeed when $`|A|+|B|>p`$ use intersection. Otherwise if the inequality fails, complete the sumset to $`|A|+|B|-2`$ elements $`s`$. The product of $`x+y-s`$ over them vanishes on $`A\times B`$ but has nonzero coefficient at $`x^{|A|-1}y^{|B|-1}`$, contradicting interpolation by reduction modulo the two monic root polynomials. Accordingly $`0\notin3G`$ forces

```math
p=3n+2,\qquad |G|=n+1,\qquad |G+G|=2|G|-1.
```

Indeed $`G+G`$ avoids $`-G`$.

**Step 4 [uses 3].** For $`2\le |A|\le n+1`$ call $`B`$ a partner if $`2\le |B|\le n+1`$ and $`|A+B|=|A|+|B|-1`$. A smallest partner meets any nontrivial translate in at most one point. Otherwise the intersection has size at least two, and both intersection and union attain the bound in Step 3 by submodularity of $`|A+\cdot|`$. There is no truncation since $`|A|+2|B|-3\le p-2`$, so the intersection is a smaller partner.

Take a smallest partner $`B`$ of $`G`$ and then a smallest partner $`C`$ of $`B`$, which exist by Step 3 and symmetry. With sizes $`b,c`$ we have

```math
b+c-1=|B+C|\ge bc-\binom c2,\qquad
b+c-1\ge bc-\binom b2
```

by the translate bound on $`B,C`$ respectively. Hence $`c\ge2b-2`$, $`b\ge2c-2`$ and $`b=c=2`$. Thus $`G`$ occupies one consecutive run in the direction $`u\ne0`$ of the difference in $`B`$. Write $`G=u(r+[0,n])`$. As $`3r+[0,3n]`$ avoids zero, $`3r=1\bmod p`$, giving $`G=u[n+1,2n+1]`$ and $`F=u[-n,n]`$.

**Step 5 [uses 2–4].** There are exactly $`n`$ multiples of three and every other speed contributes a distinct value to $`F`$. In particular exactly one speed $`M`$ is divisible by $`p`$. Every nonzero residue occurs modulo $`p`$ among $`\pm V`$. Otherwise if $`a`$ is missing, use

```math
s+a(\lfloor s/M\rfloor\bmod2)\pmod p.
```

A step $`M`$ toggles the bit and every other step avoids $`0,\pm a`$ modulo $`p`$. Unit increments use at most three residues.

In coordinates $`(x,i)=(s/u\bmod p,s\bmod3)`$ the forbidden differences in different rows have column displacement in $`[-n,n]`$. In each row the forbidden differences come from just the $`n`$ multiples of three. At least $`(n+1)/2`$ of these must account for the nonzero opposite pairs outside $`[-n,n]`$. Thus some column displacement

```math
1\le d\le(n+1)/2
```

is missing within rows.

**Step 6 [uses 5].** First let $`p\ge11`$. Assign each color $`t\bmod p`$ to the positions

```math
(t,f(t)),\quad(t+d,f(t)),\quad (y(t),g(y(t))),
  \qquad y(t)-t\in A=[n+1+d,2n+1].
```

Here $`y`$ is a permutation. Use a row function $`f`$ with $`f(t)\ne f(t-d)`$, and $`g(t)`$ the remaining row. This fills all positions exactly once. If $`f(t)\ne g(y(t))`$ everywhere, Step 5 ensures independence of each color. For $`p=11`$ a direct check below replaces this construction.

**Step 7 [uses 6].** For $`p\ge17`$ set $`h=(p+1)/2`$ if $`2d<n`$ and $`h=3d`$ if $`2d=n+1`$. In the cyclic ordering $`0,d,2d,\ldots`$ set $`f(0)=f(h)=2`$. Fill each of the two intervening arcs alternating $`0,1`$ starting with zero. Both are nonempty since $`h\notin\{0,\pm d\}`$. Thus $`g=2`$ except at $`0,d,h,h+d`$. Prescribe four images as follows.

* If $`2d<n`$, swap $`0,h`$ and swap $`d,h+d`$. Both $`\pm h`$ belong to $`A`$ and $`g(d)=g(h+d)=1`$.
* Otherwise $`p=6d-1`$, $`d\ge3`$, $`A=[3d,4d-1]`$. Send $`0,h,d,2d+1`$ to $`h,d,h+d,0`$ respectively. The displacements are $`3d,4d-1,3d,4d-2`$. At $`2d+1=8d\bmod p`$ and $`-d=(p-1)d`$ the row $`f`$ is zero by alternation after $`3d`$. Thus $`g(0)=1`$ and $`g(h+d)=1`$.

All remaining inputs have $`f\ne2`$ and all remaining outputs have $`g=2`$.

**Step 8 [uses 3,7].** For $`p\ge29`$ we have $`|A|=n+1-d\ge5`$. Choose five displacements in $`A`$ including those already used. Every nonempty set of $`k`$ remaining inputs has at least $`\min(p,k+4)`$ possible neighbors before removing the four occupied outputs by Step 3. Hence at least $`k`$ remain, and Hall's theorem completes the permutation. Each position has color equal to its column minus one of at most seven values, so at most $`1+7\cdot6=43`$ unit increments occur. This suffices for $`p\ge47`$. For $`p=17,23,29,41`$ the checker finds a completion by augmenting paths for every $`d`$, and verifies omission for each step $`(b,1)`$, $`b\ne0`$.

**Step 9 [uses 5].** For $`p=11`$, $`d=1,2`$ respectively, take the words below indexed by $`3x+i`$ from zero, using hexadecimal digits.
~~~text
0810912a325346740791892a63a645785
0673a8012549712a46803a56193257498
~~~
The checker verifies every same-color pair by Step 5 and for each $`1\le b\le10`$ finds a color permutation fixing $`0,1,2,3`$ that omits an increment under $`(b,1)`$.

**Step 10 [uses 1,5].** At $`p=5`$, $`n=1`$, use row $`i=s\bmod6`$ instead. At column difference zero the forbidden row differences are $`2,4`$, since $`M`$ is even. At column difference one the two forbidden differences are one from each of $`\{1,4\}`$ and $`\{2,5\}`$. At column difference two there is just one, either $`0`$ or $`3`$, coming from the unique multiple of three. Reverse differences use negatives. If both differences at one are even, the speed divisible by three is odd by Step 1. Then time $`1/6`$ gives distances at least $`1/3`$, so colors $`\lfloor5s/6\rfloor\bmod5`$ work with two increments by rounding. In all six remaining cases the checker finds six values $`z_i\bmod5`$ with $`z_0=0`$ for which $`(z_i,i)`$ are independent and $`z_i-z_{i-1}`$ omit a residue. Thus $`x-z_i`$ works. This proves Step 1.

**Step 11 [checks].** verify_third_divisor checks the 213 placement systems for primes $`11\le p\le149`$ with $`p=3n+2`$, all 62,811 same-color pairs, 576 small-prime increments tests, and six cases at five. Independently among 14,038 sets of size $`\lfloor p/3\rfloor+1`$ through prime 17 starting at five it verifies the fifteen exceptions to $`0\in3G`$.
