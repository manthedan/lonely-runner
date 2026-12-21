# Linear labels and lifting one digit

[Main results and proof index](README.md)

Throughout, $`p`$ is a prime. For positions with values $`y_i`$ write $`y(I)=\sum_{i\in I}y_i`$. A zero set has $`y(I)=0`$, possibly with $`I`$ empty. A system of labels $`f_i`$ vanishes on zero sets if $`f(I)=0`$ for each zero set.

## 1. Boolean degrees

For a polynomial in Boolean variables $`X_i`$, multilinearize by replacing $`X_i^j`$ by $`X_i`$ for every $`j\ge1`$. The alternating sum of its values on all subsets of $`h`$ positions equals $`(-1)^h`$ times the coefficient of their full monomial. In particular it vanishes in degree below $`h`$. Multilinear polynomials on the Boolean cube are unique, by inclusion-exclusion.

Write $`\mathbb Z_{(p)}`$ for rationals whose denominator is prime to $`p`$. For $`u\in\mathbb Z_{(p)}`$, the formal power series $`(1+z)^u`$ with coefficients $`\binom uj`$ can be reduced modulo $`p`$. Indeed, for each finite list of coefficients approximate $`u`$ by an ordinary nonnegative integer modulo a sufficiently high power of $`p`$ to absorb the factorial denominators. This also shows that the coefficients through degree $`p-1`$ depend only on $`u\bmod p`$, and through degree $`p`$ only on $`u\bmod p^2`$. Products add exponents. For $`u_i\in\mathbb Z_{(p)}`$, the coefficient

```math
[z^j]\,(1+z)^{u(I)}
```

is a Boolean polynomial in $`I`$ of degree at most $`j`$, with degree-$`j`$ coefficient $`\prod_{i\in J}u_i`$ on each monomial indexed by $`|J|=j`$. Expand $`\prod_i(1+X_i((1+z)^{u_i}-1))`$.

## 2. Linear labels

We record two elementary facts in dimension one, for a sequence of nonzero $`a_i\in\mathbb F_p`$.

* At length at least $`p+1`$, labels $`v_i\in\mathbb F_p`$ vanishing on every zero set satisfy $`v_i=\lambda a_i`$ for a single $`\lambda`$. Indeed the degree-$`p`$ coefficients of $`(1-a(I)^{p-1})v(I)=0`$ imply $`\sum_{i\in J}v_i/a_i=0`$ for every $`p`$-set $`J`$. Compare two such sets differing in one position.
* At length at least $`2p-1`$, labels in **any** abelian group vanishing on every zero set are the values of a homomorphism from $`\mathbb F_p`$. Take disjoint blocks $`A,B`$ of $`p-1`$ positions each, leaving a position $`j`$. Each block covers every residue by its subset sums, since adding a nonzero term increases the number of residues until all are present. The label sum on a subset of $`A`$ of sum $`t`$ is therefore a function $`F(t)`$, by completion with a subset of $`B`$ of sum $`-t`$. That subset has label sum $`-F(t)`$. Similarly $`F(t+a_j)=F(t)+v_j`$ by completing with $`B`$. Since $`F(0)=0`$ and $`a_j`$ generates, $`F`$ is a homomorphism. This accounts for all labels, including any other leftover positions by completion with $`B`$.

**Plane hypotheses.** Let $`r\ge3p-1`$, $`V=\mathbb F_p^2`$ and $`y_i\in V\setminus\{0\}`$ for $`1\le i\le r`$. Suppose no line through zero has more than $`2p-2`$ terms. Here and below all sizes count positions.

**Claim.** Every $`v_i\in\mathbb F_p`$ vanishing on all zero sets has the form $`v_i=u(y_i)`$ for a linear functional $`u`$ on $`V`$.

First suppose a line $`L`$ has $`h\ge p+1`$ terms. Use the first fact on $`L`$ and subtract an extension of this functional to $`V`$. The labels now vanish on $`L`$ and vanish in sum on every zero set in the quotient $`V/L`$ of the outside positions, since $`L`$ covers all sums. There are at least $`p+1`$ such positions by $`r\ge3p-1`$ and $`h\le2p-2`$. Apply the first fact again.

The same argument works if the maximum line size is $`p`$. For a line of size $`p`$, there exists a subset of the outside terms summing into $`L`$ to a nonzero value. Otherwise the component along $`L`$ would vanish on every quotient zero set outside, so by the first fact all outside terms would lie in one line, impossible since there are at least $`2p-1`$ of them. Adjoin the sum of this subset and its label as one extra position on $`L`$ to apply the first fact there. This proves the assertion for line size $`p`$ as well.

Suppose now every line contains at most $`p-1`$ terms. Set

```math
R=\mathbb F_p[Z,W]/(Z^p,W^p),\qquad l_i=a_iZ+b_iW,
  \qquad C(B)=[Z^{p-1}W^{p-1}]\prod_{i\in B}l_i
```

for $`|B|=2p-2`$. Some $`B`$ has $`C(B)\ne0`$. Indeed construct a nonzero product greedily. In $`R`$ the simultaneous annihilator of $`Z,W`$ is spanned by $`Z^{p-1}W^{p-1}`$, by the monomial basis. Before the final degree, at most one line of linear forms kills the product. There are always more than $`p-1`$ unused terms.

For $`|J|=2p-1`$, the coefficient of $`J`$ in the zero-set indicator times $`v(I)`$ gives

```math
\sum_{i\in J}v_i C(J\setminus\{i\})=0. \tag{1}
```

Indeed the common factor $`((p-1)!)^2`$ is nonzero. With $`J=B\cup\{j\}`$ this shows $`v_j`$ is a fixed linear functional of $`y_j`$ for $`j\notin B`$, since each other term is linear in $`y_j`$. Subtract that functional. For each $`i\in B`$ we can replace $`i`$ by some $`j\notin B`$ with $`C(B-i+j)\ne0`$, since the associated linear functional is nonzero at $`y_i`$ and the outside terms span $`V`$. The new outside labels are again linear by (1). They vanish on the original outside terms except possibly $`j`$, which still span $`V`$ since at least $`p`$ remain. They thus vanish at $`i`$. This proves the claim.

## 3. A lift modulo the prime squared

**Claim.** Under the plane hypotheses of §2, let $`f_i\in\mathbb Z/p^2`$ vanish on zero sets, with at least one $`f_i`$ nonzero modulo $`p`$. Then some line contains $`h\ge p+1`$ terms with $`r-h\le2p-2`$.

Apply the claim of §2 to $`f\bmod p`$. Choose coordinates $`y_i=(a_i,b_i)`$ with $`a_i=f_i\bmod p`$, using the nonzero functional furnished by the claim.

If the vertical line $`a=0`$ contains $`h\ge p+1`$ terms, restrict $`f`$ to it. The first one-dimensional fact applied to $`f_i/p`$ modulo $`p`$ gives $`f_i=p\lambda b_i`$ there. Subtract $`p\lambda b_i`$ globally. The outside labels now vanish modulo $`p^2`$ on all quotient zero sets by completion on the vertical line. If $`r-h\ge2p-1`$ the second one-dimensional fact would make them killed by $`p`$, whereas $`a_i\ne0`$ outside. Hence $`r-h\le2p-2`$. If the vertical line has exactly $`p`$ terms, augment it with a nonzero sum of outside positions as in §2. This works because $`r-p\ge2p-1`$ exceeds the maximum permitted line size. The extra label is divisible by $`p`$. The same argument then gives a contradiction.

It remains to consider at most $`p-1`$ vertical positions. For every $`J`$ of size $`3p-2`$,

```math
[Z^{2p-1}W^{p-1}]\prod_{i\in J}(a_iZ+b_iW)=0. \tag{2}
```

Indeed multiply the zero-set indicator $`(1-a(I)^{p-1})(1-b(I)^{p-1})`$ by $`\binom{f(I)}p`$ using integer representatives of the labels. This vanishes identically since $`f(I)=0\bmod p^2`$ on zero sets and the degree-$`p`$ binomial sees only two digits. Its degree-$`(3p-2)`$ coefficients are those in (2) times $`((p-1)!)^2\binom{2p-1}p\ne0`$ in $`\mathbb F_p`$. To see the factor, choose the $`p`$ positions for the binomial among the $`2p-1`$ positions contributing $`a_i`$.

Fix any $`3p-1`$ positions, of which $`v\le p-1`$ are vertical. For the others let $`c=b_i/a_i`$ denote the slopes, counted with multiplicity, and put

```math
F(X)=\prod_c(X-c)=X^{2p}G(X)+H(X),
  \qquad \deg G=p-1-v,\quad \deg H<2p.
```

Omitting one nonvertical position with slope $`c`$ in (2) gives $`[X^{2p-1}]F(X)/(X-c)=0`$, after removing the nonzero factors and the sign. By polynomial division this coefficient is $`G(c)`$. Thus every root of $`F`$ is a root of $`G`$. Consequently

```math
F\mid GF'-G'F=GH'-G'H.
```

For a root of multiplicity $`m`$, the factor $`G`$ contributes at least one to the multiplicity of $`GF'`$ in addition to the $`m-1`$ from $`F'`$. The right side has degree below $`\deg F`$ and so vanishes. Reduce the fraction $`H/G`$ to lowest terms. The derivative identity forces both numerator and denominator to have derivative zero by coprimality (the zero numerator is harmless). The denominator has degree below $`p`$, hence is constant, and $`H/G=A X^p+B`$ for some $`A,B\in\mathbb F_p`$. Therefore

```math
F=G(X)(X^2+AX+B)^p.
```

The quadratic splits since $`F`$ does. Its roots are distinct since a line cannot have $`2p`$ terms. Both roots already occur in $`G`$, so the selected positions have two nonvertical lines of size at least $`p+1`$.

This is true for every selection of $`3p-1`$ positions. There cannot be three lines of size at least $`p`$, since we could select $`p,p,p-1`$ from them. Thus there are exactly two lines of size at least $`p+1`$. Each has at most $`2p-2`$ terms outside it, for otherwise we could select $`3p-1`$ positions including at most $`p`$ on that line. This proves the assertion.

## 4. A restriction on the number of fibers

Let $`L`$ be a set of $`h`$ positions with $`p+1\le h\le 2p-2`$ and $`a_i\ne0`$ in $`\mathbb F_p`$. Fix $`T\subseteq\mathbb F_p`$ containing zero. Suppose labels $`g_i\in\mathbb Z/p^2`$ have at least one nonzero reduction modulo $`p`$, vanish in sum on the zero fiber and have constant sum on each fiber $`a(U)=t`$, $`t\in T`$. Then

```math
|T|\le 2p-1-h. \tag{3}
```

Modulo $`p`$, the first fact of §2 gives $`g_i=\lambda a_i`$ for a fixed $`\lambda\ne0`$. Form the polynomial

```math
W(t)=\sum_{U\subseteq L}(-1)^{|U|}
(1-(a(U)-t)^{p-1})\binom{g(U)}p\quad\text{over }\mathbb F_p.
```

Use integer representatives for $`g_i`$. On each fiber with $`t\in T`$, the binomial is constant modulo $`p`$ and the sum of signs on the fiber is zero since $`h>p-1`$. Hence $`W(t)=0`$ there. Its degree is at most $`2p-1-h`$ by the same total degree argument. The coefficient of $`t^{2p-1-h}`$, up to sign, is

```math
\binom{p-1}{h-p}(h-p)!\binom hp\lambda^p\prod_{i\in L}a_i\ne0.
```

Indeed $`p`$ positions must supply the top monomial of the binomial, and the other $`h-p`$ the monomial from $`a(U)^{h-p}`$. Here $`p\le h<2p`$ ensures $`\binom hp\equiv1\pmod p`$. The polynomial has degree exactly $`2p-1-h`$, proving (3).
