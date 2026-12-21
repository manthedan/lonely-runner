# Interpolation in eight short directions

[Main results and proof index](README.md)

## 1. A patch

Use the [coefficient problem](README.md#2-the-coefficient-problem), with

```math
\mu\ge 2.70,\qquad 0\le\eta=1-\alpha\le 0.00694,\qquad
k=8,\qquad t=0.007.
```

Let $`T=\lceil N^t\rceil`$ and $`s=(s_1,\ldots,s_k)`$ be a fixed list of nonzero integer steps of polynomial magnitude, allowed to depend on $`N`$. Consider a patch of structural labels

```math
Z(x)=z_0+\sum_{i=1}^k s_i x_i,\qquad
x\in\{0,\ldots,T-1\}^k. \tag{1}
```

We work with a fixed pair $`v,w=N^{\mu+o(1)}`$ with $`(v,w)=N^{o(1)}`$. The occupied set $`\Omega`$ in (1) has at least $`N^{kt-\eta-o(1)}`$ points. Each refers to a different label, and carries a primitive relation

```math
a v+b w=c Z(x),\qquad
|a|,\ |b|,\ c=N^{\alpha+o(1)},\qquad (c,w)=N^{o(1)}.
\tag{2}
```

Assume that the $`c`$ are distinct on $`\Omega`$. One also has $`(a,c)\mid w`$ by primitivity.

Every nonzero polynomial of fixed degree in the $`k`$ variables vanishes on at most $`O(T^{k-1})=o(|\Omega|)`$ points of the box, by induction in one variable. We prove that after discarding $`o(|\Omega|)`$ entries there are integral polynomials $`P,R,Q`$ with polynomially bounded coefficients and

```math
vP+wR=ZQ,\qquad
\deg P,\deg R\le2,\qquad \deg Q=1,\qquad
(P(x),R(x),Q(x))=d_x(a,b,c) \tag{3}
```

for nonzero integers $`d_x`$. Here $`P,Q`$ are coprime over $`\mathbb Q`$, and all coefficients of the three polynomials together have gcd one.

## 2. A bounded degree

For $`n=24`$ form the matrix with one row per occupied cell and column blocks

```math
\big(a x^I\big)_{|I|\le n},\qquad
\big(c x^J\big)_{|J|\le n+1}.
```

Write $`A=\binom{n+k}k`$ and $`B=\binom{n+1+k}k`$ for the block widths. In a maximal square minor of order $`A+B`$, multiply every first-block column by $`v`$ and subtract $`Z(x)c x^I`$ using columns of the second block. The modified columns have entries $`-wbx^I`$. Thus every nonzero minor would have magnitude at least $`(w/(v,w))^A`$.

The sum of the degrees of the monomials through degree $`n`$ is $`Akn/(k+1)`$ by symmetry on including a slack exponent. Since $`B/A=1+k/(n+1)`$ the upper exponent for the absolute minor, divided by $`A`$, is at most

```math
\left(2+\frac{k}{n+1}\right)\alpha+
  \frac{k(2n+k+1)}{k+1}t
  \le 2.32+\frac{456}{9}(0.007)<2.70.
```

Thus the matrix has deficient rank. By the polynomial zero bound the second block alone is independent. We get $`a/c=P/Q`$ away from the zeros of $`Q`$, of degrees at most $`n+1,n`$ respectively. Take coefficients by fixed-order minors and cancel common polynomial factors, preserving polynomial height by the [integer factor bound](../polynomial-lifts/digits.md#3-application-by-rows). Both polynomials are nonzero.

## 3. Lowering the degree on a line

Choose an integer direction $`u=(1,u_2,\ldots,u_k)`$ of bounded size on which both top homogeneous forms of $`P,Q`$ are nonzero. This is possible by the grid zero bound applied to their product at first coordinate one, using a sufficiently large fixed grid. Write $`x=r u+(0,y)`$ with $`r=x_1`$ and $`y\in\mathbb Z^{k-1}`$. All relevant $`y`$ have size $`O(T)`$. Except for $`O(T^{k-2})`$ choices of $`y`$, the two specialized polynomials in $`r`$ are coprime. Indeed their leading coefficients are nonzero constants and their resultant is a nonzero polynomial of bounded degree in $`y`$, by the invertible change of variables and Gauss's lemma. Constant polynomials require no exception.

Each exceptional line has at most $`T`$ points. Thus some nonexceptional line has a number of retained points tending to infinity. On this line form the five columns

```math
c,\quad cr,\quad cr^2,\quad a,\quad ar.
```

Every minor of order five has absolute value at most $`N^{5\alpha+4t+o(1)}`$, and a nonzero one would have magnitude at least $`(w/(v,w))^2`$ by (2) since $`Z`$ restricts to an affine polynomial. Hence all vanish. As $`c,cr,cr^2`$ are independent, $`a/c`$ agrees with a quotient of degrees at most two and one except at most one entry. Cross multiplication with $`P/Q`$ gives an identity on this line by the univariate root bound. Coprimality and preservation of both degrees now give $`\deg P\le2`$ and $`\deg Q\le1`$ on the original box.

If $`Q`$ were constant, every reduced denominator of $`a/c`$ would divide a common nonzero integer of polynomial magnitude. By $`(a,c)\le N^{o(1)}`$ this would permit only $`N^{o(1)}`$ distinct $`c`$, impossible. Thus $`\deg Q=1`$. Set $`R=(ZQ-vP)/w`$, clear denominators jointly and make the triple primitive in its coefficients. The identity and the primitivity in (2) give (3).
