# A progression among the large rows

[Main results and proof index](../README.md)

Use [the profile setup](profile.md). In each row choose a coordinate in $`\mathbf F_p`$, with the standard Chinese remainder coordinate when $`p\nmid |H|`$. Write $`B_x`$ for the row at $`x\in H`$, $`e_x=|B_x|-k`$, $`D=\mathbb E(-e)_+`$ and

```math
d_j=\Pr(e\ge j),\qquad T_j=\mathbb E(e-j)_+,\qquad
\gamma_x=\sum_{r\mid\gcd(x,|H|)}\frac1r,\qquad
\rho_x=\prod_{r\mid\gcd(x,|H|)}(1-1/r).
```

The indices $`r`$ are prime. Call $`x,y`$ partners if they are primitive in $`H`$, namely $`\gcd(x,y,|H|)=1`$. The density of partners of $`x`$ is $`\rho_x\ge1-\gamma_x`$.

**Claim.** We have $`T_1<10^{-5}`$. Moreover there exists $`x`$ with $`\gamma_x\le .075`$ such that $`B_x`$ is an arithmetic progression of length $`k+1`$. In the sequential setup both conclusions hold eventually.

## 1. Partner cycles

Call $`p`$ simple when $`p\nmid |H|`$, repeated otherwise. In the simple case, three rows at a primitive zero-sum triple have no zero-sum other than possibly $`0+0+0`$. If their sizes are all at least two and sum to $`p+2`$, they are progressions of common difference with zero at the same end of each. To see this take the largest, $`W`$, as target up to sign, so $`|W|\ge3`$. The other two, $`U,V`$, satisfy

```math
p+1-|W|=|U|+|V|-1\le|U+V|\le p+1-|W|\le p-2.
```

Vosper's theorem gives two progressions of common difference. Their sum contains zero only as $`0+0`$, so zero is at the same end of both progressions, and $`W`$ is forced by equality. We orient the difference to have zero at the initial end. Such an orientation is unique. Indeed in a progression of length $`s`$ with $`2\le s\le p-2`$, translation by a nonzero step overlaps it in $`s-1`$ points only for the two signed differences, by counting overlaps of an interval and its translate.

Fix $`x`$ with $`e_x\ge j`$, $`2\le j\le6`$, and use any $`k+j`$ entries as a marker. Translation by $`x`$ permutes its partners in cycles. Trim every row to size at most $`k+q`$ by retaining exactly $`\min(|B_y|,k+q)`$ arbitrary entries, with $`1\le q\le6`$. On a cycle, the average size of these rows is at most $`k+\lambda`$ with the following choices.

* For repeated $`p`$ use $`\lambda=(2-j)/2`$ when $`q\le k+2-j`$.
* For simple $`p`$ use $`\lambda=(3-j)/2`$ when $`q\le k+3-j`$.
* For simple $`p`$ use $`\lambda=(7/3-j)/2`$ when $`q\le k+1-j`$.
* For simple $`p`$ at $`j=2`$ use $`\lambda=1/(p-3)`$ when $`q\le k-2`$.

The first two bounds follow on summing the pair bounds at successive positions, using [the row inequality](profile.md#1-setup) and symmetry. Indeed adjacent rows together with the marker, negating the output row, have no primitive zero-sum, with any carry allowed for in the repeated case. Empty rows give the same bounds by the cap. For the third choice any equality pair of the second bound must have both sizes at least two, so the oriented progression conclusion applies. The output row is a progression from zero in the *opposite* direction to the marker. Thus the row following the output cannot contain zero, as the marker and output sum to zero at nonzero entries. Neither of the next two edges can give equality. Equality occurs on at most one third of the edges, giving the third choice.

## 2. A cycle bound at excess two

For the last choice, any edge with sum above $`2k`$ has sum $`2k+1`$. The oriented progression conclusion applies. If such an edge exists, dilate to identify the marker with $`B=[0,k+1]`$. Write $`U_i`$ for the trimmed rows around the cycle, with sizes $`r_i`$. We have

```math
U_{i+1}\cap(B+U_i)\subseteq\{0\},
```

with a common element allowed only through $`0+0`$. Put $`d_i'=2k-r_i-r_{i+1}`$. Call an edge strong when both rows are nonempty and their sizes sum to at least $`k+1`$. Every other edge costs $`d_i'\ge2`$ by $`q\le k-2`$.

At a strong edge each of its rows has exactly one gap of at least $`k+1`$ consecutive missing residues. For $`U_i`$ this follows by taking the union of its translates by $`[0,k+1]`$. Two such gaps would give size at least $`r_i+2(k+1)`$, implying $`r_i+r_{i+1}\le k`$. With no such gap the sum fills the group, and a surviving output zero forces $`U_i`$ to miss $`-1,\ldots,-(k+1)`$, also impossible. The argument with $`-B`$ works from the other end.

Let $`a_i`$ be the first occupied point after the long gap whenever defined. Put $`\epsilon_i=1`$ if the rows on a strong edge both contain zero, $`0`$ otherwise. When $`\epsilon_i=1`$, the gap preceding zero in $`U_i`$ has length at least $`k+1`$, hence $`a_i=0`$. If $`U_i`$ occupies a span of $`l_i`$ positions starting at $`a_i`$, all of $`U_{i+1}`$ lies in the consecutive positions from $`a_i+l_i+k+1`$ through $`a_i+p-1+\epsilon_i`$. The complement has length at least $`k+1`$, so the first occupied position here is $`a_{i+1}`$. As $`l_i\ge r_i`$, we obtain integers $`u_i,v_i\ge0`$ such that

```math
a_{i+1}\equiv a_i+r_i+k+1+u_i\pmod p,\qquad
u_i+v_i=d_i'+\epsilon_i.
```

Indeed let $`u_i`$ account for the excess span and the initial unoccupied positions in the allowed interval, and take $`v_i`$ to be the remaining unused space. Two consecutive strong edges give

```math
a_{i+2}-a_i\equiv k+1+\epsilon_i+u_{i+1}-v_i\pmod p.
```

Along each parity of a run of strong edges, take consecutive occurrences of $`\epsilon=1`$ separated by $`2t`$ edges. Their initial points are both zero. Thus the summed costs $`u_{i+1}+v_i`$ over these $`t`$ two-step moves are at least one unless

```math
t(k+1)+1\equiv0\pmod p,
```

which requires $`t\ge(p-3)/2`$ since $`3(k+1)=p+2`$. The charged costs are disjoint across all intervals and both parities. On a run of length $`L`$ the sum of the two-step counts is at most $`L`$, and there are at most two trailing occurrences. Therefore

```math
-\sum_{\mathrm{run}}d_i'\le2L/(p-3)+2.
```

The edges outside the runs absorb both trailing costs per run. If the cycle is entirely strong apply the estimate to arbitrarily many repetitions and divide out. This proves the final average bound.

## 3. Arithmetic tails

Use subscripts $`*,0`$ for conditioning on labels nonzero and zero modulo seven, respectively, of probabilities $`6/7,1/7`$. Put $`\rho'_x`$ equal to $`\rho_x`$ with the factor at seven omitted, and $`\gamma'_x`$ equal to $`\gamma_x`$ without this prime. In either conditional distribution $`\rho'_x`$ is a product with each eligible prime $`r\ge13`$ included independently with probability $`1/r`$.

For $`j>3`$ and $`e_x\ge j`$ we have

```math
\rho_x\le 2D/\min(k,j-3). \tag{1}
```

Indeed the two deficits $`(-e)_+`$ on each adjacent pair of partners sum to at least $`j-3`$ if nonempty and at least $`k`$ otherwise. By the profile estimate $`D<1.1`$. The hundredth moment of $`1/\rho'_x`$ is less than $`13000`$. Multiply

```math
1+\frac{(r/(r-1))^{100}-1}{r}
```

over all primes one modulo three from thirteen through $`10^4`$, rounding the product up at scale $`10^{15}`$. The tail adds a factor at most $`9900/9800`$ as in [the moment bound](../../coprime-sparse-seven/rank.md#4-counting-the-rare-positions). Consequently

```math
\max(T_{6,*},T_{6,0})\le
  13000\left(\frac{2.2\cdot7}{6\cdot4}\right)^{100}
\sum_{j=7}^{2k+1}
  \left(\frac4{\min(k,j-3)}\right)^{100}
  <10^{-12}.
```

Indeed the sum is less than twelve by bounding the nonconstant part by $`1+4/99`$ and the constant part by $`2k(4/k)^{100}\le8`$.

Use the following upper bound $`F(s)`$ on $`\Pr(\gamma'_x\ge s)`$ in either distribution. Take all primes one modulo three from thirteen upwards, omitting $`p`$ if simple and $`p\in\{13,19\}`$. Enumerate thirteen and nineteen when present, then the first thirteen primes above nineteen. Use exact probabilities and round the reciprocal of each enumerated prime above nineteen upwards at scale $`10^5`$. For a remaining threshold $`t>0`$ use the minimum of one and the exponential bounds

```math
\exp\left(\frac{\lambda}{10^4-\lambda}-\lambda t\right)
\prod_r\left(1+\frac{\exp(\lambda/r)-1}{r}\right)
```

over $`\lambda=50,100,200,300,400,500,700,900,1200,1600`$. The product runs over the unenumerated primes through $`10^4`$. The positive first term in the exponent bounds the logarithm of the tail moment by $`e^v\le1/(1-v)`$ and $`\sum_{d>10^4} d^{-2}\le10^{-4}`$.

The [checker](tail.py) uses scale $`10^{15}`$ for these upper bounds. Bound a positive exponential $`e^v`$ by $`(1-v/2^{16})^{-2^{16}}`$, rounding up at the reciprocal and after each squaring. Round products upwards and use the factor $`1/(1+\lambda/10^5)`$ per threshold step $`1/10^5`$ for the negative exponential. Before applying the enumerated contributions above nineteen, round the threshold down, deduct one more step and truncate to $`[0,1]`$. In the sequential setting the estimates apply in the limit. Extra primes tending to infinity change the logarithmic moment by $`o(1)`$ and contribute $`o(1)`$ in expectation to $`\gamma'_x`$. The extra step of slack absorbs $`o(1)`$ threshold changes.

## 4. Iteration

Write $`a=\mathbb E_0 e`$, $`b=\mathbb E_* e`$. We have $`a+6b\ge7/3`$, so

```math
b\ge(4/3-T_{1,0})/6. \tag{2}
```

For every $`e_x\ge j`$, each applicable choice in §1 gives

```math
\rho_x\le\frac{q-1/3+T_q}{q-\lambda}=:u.
```

Indeed among partners the trimmed average excess is at most $`\lambda`$, elsewhere at most $`q`$. For $`x\equiv0\bmod 7`$ we can also use only nonzero residue classes modulo seven, which are unions of cycles. This gives

```math
\rho'_x\le\frac{q-b+T_{q,*}}{q-\lambda}=:v.
```

Consequently

```math
d_{j,*}\le F(1-u),\qquad d_{j,0}\le F(1-\min(v,7u/6)). \tag{3}
```

Likewise we can use (1) as an upper bound on $`\rho_x`$, multiplying it by $`7/6`$ when bounding $`\rho'_x`$ on the central class.

We record one more inequality for $`b`$. Whenever $`b>F(g)+3T_{1,*}`$,

```math
b\ge (5/6-T_{2,0}-3T_{1,*}-3g/2)/5. \tag{4}
```

Take a nonzero residue class modulo seven with highest mean excess, at least $`b`$. Its mean excess beyond one is at most $`3T_{1,*}`$ by symmetry. The hypothesis gives a label $`y`$ there with $`e_y\ge1`$ and $`\gamma'_y\le g`$. Use $`k+1`$ entries of its row as marker. For uniform $`x`$ in the central class compare its row trimmed to $`k+2`$ with the rows at $`y\pm x`$ trimmed to $`k+1`$. Use opposite trimmed input rows at $`x,-x`$ for this comparison, choosing either sign first. Except on at most a fraction $`g`$, these are partner edges. Each pair then has size at most $`2k+2`$. Equality is possible only for simple $`p`$ and requires the oriented progression conclusion since both sizes are at least two. The rows at $`x,-x`$ cannot both have the required orientation. Thus the average of the two pair sizes is at most $`2k+3/2`$, or at most $`2k+3`$ on bad pairs. Averaging gives

```math
a+b\le3/2+T_{2,0}+3T_{1,*}+3g/2,
```

which proves (4).

Run `python3 -IB tail.py`. The function `check` uses $`k=4,6,10`$, with ten representing all larger values by weakening the caps, and both choices for repetition. It starts with the bounds on $`d_{i,*},d_{i,0}`$ for $`1\le i\le6`$ from $`d_i\le E/i`$ and the box $`[0,1]`$. For ten rounds it obtains the $`T`$ bounds by summation with the $`10^{-12}`$ tail, lower-bounds $`b`$ by (2) and (4) at $`g=1/10,1/20`$, and updates upper bounds on $`d`$ by (1), (3) and monotonicity. The final bounds on $`T_{1,*},T_{1,0}`$ are each strictly below $`10^{-5}`$. This proves the first claim.

## 5. Finding a progression

Let $`Y=\{x:e_x\ge1\}`$. Suppose no label as claimed exists. Then

```math
\mu Y\ge1/3+D-10^{-5}.
```

A primitive additive triple in $`Y`$ requires all three rows to have exactly $`k+1`$ entries and $`p`$ simple. By §1 the two input rows are progressions starting from zero with common difference $`d`$, the output row such a progression with difference $`-d`$. For each pair of differences $`\{d,-d\}`$, discard the less frequent of the two types of rows, retaining all other rows. In the repeated case discard nothing. The retained labels form a set with no primitive additive triple in $`H`$. Its density is at most $`8/23`$ by the [eight twenty-thirds theorem](../../coprime-twentythree/). By assumption all the discarded types before this halving lie over $`\gamma_x>.075`$, of probability at most $`1/7+(6/7)\cdot .09`$ by the full bound of §3 with no omission. Thus

```math
\mu Y\le 8/23+.11,\qquad D<.125.
```

Choose $`x\in Y`$ with $`\gamma_x\le .075`$ and $`|B_x|=k+1`$, possible by the preceding estimates. Next choose $`y\in Y`$ a partner with both $`|B_{x+y}|,|B_{x-y}|\ge k`$. The total excluded proportion is at most $`.075+2D<\mu Y`$.

Use $`U=B_x`$ and any $`k+1`$ elements $`V`$ of $`B_y`$. In the repeated case $`|U\pm V|\le2k+1`$ even with carries, so Vosper gives the desired contradiction. In the simple case $`|U\pm V|\le2k+2`$, and by Vosper we are done unless both equal $`2k+2`$. Then both sums must have zero represented uniquely at $`0,0`$. In particular $`U,V`$ contain zero and their nonzero parts are disjoint even up to sign.

For $`p\ge19`$, [Hamidoune and Rødseth, Theorem 3](https://matwbn.icm.edu.pl/ksiazki/aa/aa92/aa9235.pdf#page=2) applied to $`U+V`$ places the sets in progressions of length $`k+2`$ of common difference $`d`$. Here both sets have size at least three and the sum has size $`|U|+|V|`$ between seven and $`p-4`$. From zero one can take at least three steps along each progression in one of its two directions, and only one position can be missing. Each set therefore meets at least two of the three pairs $`\{\pm jd\}`$, $`1\le j\le3`$, contradicting disjointness. For $`p=13`$ the function `progressions` in [the checker](tail.py) enumerates both size-five sets containing zero, requiring disjointness up to sign away from zero and excluding progression first sets. It verifies that at least one sum then has size above ten. This proves the claim.
