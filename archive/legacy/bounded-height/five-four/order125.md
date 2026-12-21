# Binomial moments at order 125

**Theorem.** In $`G=\mathbb Z/125`$, suppose $`E`$ contains at least 51 units and meets each of the four unit classes modulo five. Then one of the following two sets is contained in $`E`$ for some $`z,h`$ with $`5\mid z`$ and $`5\nmid h`$.

```math
z+\{1,2,3,4\}h,\qquad z+\{-1,1,2,3\}h.
```

In particular the [law](README.md) of mass $`1/4`$ follows.

The proof uses the [small integer checker](order125.cpp). Its only field computations are modulo five.

## Supported functions

Put $`N=25`$. For $`i=1,2,3,4`$ let $`A_i`$ be the set of labels $`x\in\mathbb Z/N`$ with $`i+5x\in E`$. For any $`A\subseteq\mathbb Z/N`$ consider the space of $`\mathbb F_5`$-valued functions supported on $`A`$. Use the ordered basis

```math
B_j(x)=\binom{x}{j}\bmod5,\qquad 0\le j<N,
```

with representatives from zero through $`N-1`$. This is a basis of the full function space by triangularity. Call an index available if it is the last nonzero basis index of a function supported on $`A`$. The number of available indices is $`|A|`$ by elimination.

The unavailable indices form a downset for the coordinatewise order on the two base-five digits. Indeed $`B_j(x)=B_{j_0}(x_0)B_{j_1}(x_1)`$ by expanding $`(1+T)^x`$ modulo five, with subscripts indicating digits. Multiplication by $`x_r`$ raises the leading index $`j`$ by $`5^r`$ when $`j_r<4`$, preserving support. This follows from

```math
x_r B_s(x_r)=sB_s(x_r)+(s+1)B_{s+1}(x_r),
```

where the second term vanishes at $`s=4`$. Any lower index contributes only to indices strictly below $`j+5^r`$. Thus availability is upward closed in the digits.

For nonempty $`A`$ its downset is proper. There are 251 possible proper downsets, enumerated by five nonincreasing row lengths between zero and five, excluding the full square.

## Testing the four downsets

For each pattern choose $`u=1,2,3,4`$, using only $`u=1,2`$ in the first pattern. There are six choices in all. Put $`h=u+5y`$, $`z=5x`$. In a given choice, let $`c_i`$ be the offset with $`u c_i\equiv i\pmod5`$ and $`d_i=(uc_i-i)/5`$. The four tested labels are

```math
L_i(x,y)=x+c_i y+d_i\pmod N.
```

For an exponent tuple $`v\in\{0,\ldots,24\}^4`$ let $`F(v)\in\mathbb F_5^6`$ list the six values

```math
\sum_{x,y\in\mathbb Z/N}\prod_{i=1}^4 B_{v_i}(L_i(x,y)).
```

Call $`v`$ a witness if $`F(v)`$ lies outside the span of all $`F(w)`$ with $`w_i\le v_i`$ in the ordinary integer order for all $`i`$ and $`w\ne v`$. If every $`v_i`$ were available in the corresponding class, choose a supported function in each class with leading index $`v_i`$ and leading coefficient one. When both patterns are absent, the product of these four functions vanishes pointwise in each of the six tests. Expanding and summing gives $`F(v)`$ plus a linear combination of the indicated lower vectors, a contradiction. Hence every witness is hit by at least one of the four downsets.

The checker builds the moments by starting with the physical four-label counts in each test and applying the binomial transform in each coordinate. The map $`(x,y)\mapsto(L_i(x,y))_i`$ is injective since the difference of any two slopes is a unit. Thus each initial count is zero or one. It stores the span of the ordinary box ending at each $`v`$, using the four predecessor boxes before testing and inserting $`F(v)`$. This gives 32,073 witnesses.

For every choice of the first three proper downsets the fourth must contain the fourth coordinate of each witness missed by those three, together with every index below it in the digit order. The checker takes their union and discards the case if that union is the full square. The smallest possible total of the four sizes is 50. Consequently $`\sum_i |A_i|\le100-50`$ when the patterns are absent, proving the theorem.

## Replay

```sh
c++ -O3 order125.cpp -o ./four-order125
./four-order125
```

Expected output

```text
32073 witnesses 48=7585 49=9120 50=9600 51=5768
251 ideals
minimum 50
PASS
```
