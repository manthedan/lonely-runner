# Dense odd marks at cofactor two

[Results and proof index](README.md)

Suppose a tuple of length $`4p-2`$ in $`\mathbb F_p^3\oplus C_2`$ is zero-sum-free. Call the positions marked one odd and those marked zero even. Let $`O,E`$ denote these two sets, $`h=|E|`$, and $`x_i`$ the projection of position $`i`$. Use $`x(I)`$ for the sum over $`I`$.

**Necessary conditions.** For every prime $`p\ge5`$ we must have $`h\ge4`$. If $`h=4`$, the following hold.

- Some $`3p-2`$ odd positions have projection sum zero.
- Each prescribed triple of even positions can be completed by $`p-2`$ odd positions to a projected zero of length $`p+1`$.
- All four even projections lie on a common affine plane avoiding the origin.

These conclusions are conditional on the hypothetical tuple. They leave open whether one with $`h=4`$ exists. The proof of the three conditions uses only the classical prime-power Davenport formula and a Boolean coefficient calculation. We first record a separate asymptotic consequence of flag stability.

## 1. Projected zeros and the odd positions

For every odd prime $`p`$, each nonempty projected zero $`I`$ has odd mark sum. Two such zeros cannot be disjoint, since their union would have mark zero. By the [prime-power formula](https://arxiv.org/pdf/2611.20197#page=1), $`D(\mathbb F_p^3)=3p-2`$. Consequently

```math
p+1\le |I|\le 3p-2.
```

A zero of length at most $`p`$ would leave at least $`3p-2`$ positions for another. A zero longer than $`3p-2`$ would contain a nonempty proper projected zero in any $`3p-2`$ of its positions. The remainder of the original zero would give a disjoint one.

The augmented list $`(x_i,1)`$, $`i\in O`$, in $`\mathbb F_p^4`$ is zero-sum-free. The only multiple of $`p`$ in the length interval is $`2p`$, an even number, whereas a projected zero using only odd positions has odd length. Also, no projected point in the original tuple occurs more than $`p-1`$ times, since $`p`$ copies would sum to zero in projection.

**Asymptotic consequence.** Consider a family of such tuples with $`p\to\infty`$ and $`h=o(p)`$. The augmented list has length divided by $`p`$ tending to four. By [Gao, Geroldinger, Wang and Zeng, v5, Theorem 5.9](https://arxiv.org/pdf/2611.24775v5#page=27), on a subsequence there is a basis with $`p+o(p)`$ positions in each ordinary row, the coset of the span of the preceding basis vectors through the current vector.

In fact the row-size conclusion holds for the family by choosing at each prime a basis minimizing the maximum absolute row-size error from $`p`$. A subsequence with minimum error at least $`\delta p`$ for fixed $`\delta>0`$ would contradict the same theorem.

Choose an actual term $`b_j=(v_j,1)`$ from row $`j`$. This triangular change of basis preserves every earlier span and every row coset. All earlier coefficients of a term in row $`j`$ must sum to zero, by the last coordinate. Thus the first two rows are constant, while the third and fourth consist of terms of the respective forms

```math
b_3+t(b_1-b_2),\qquad b_4+t(b_1-b_2)+u(b_1-b_3),
  \qquad t,u\in\mathbb F_p.
```

The two constant rows here have size $`p+o(p)`$. This does not give the three exact multiplicities required by the [full-stock theorem](full-stocks.md).

## 2. Alternating counts

From now on take $`p\ge5`$. Let $`[a]_p`$ be the least nonnegative residue. The length of any nonempty projected zero is determined by its residue modulo $`p`$ and the parity of its number of even positions. Writing $`|I|\equiv2s\pmod p`$ with $`0\le s<p`$ gives

```math
|I|=\begin{cases}
  p+2s,& |E\cap I|\text{ even},\\
  p+1+2[s+(p-1)/2]_p,& |E\cap I|\text{ odd}.
\end{cases}
```

Indeed $`|O\cap I|`$ is odd, and at most one integer in the length interval has both the required parity and residue. A value outside the interval excludes the prescribed zero.

For $`J\subseteq E`$ and $`r\in\mathbb F_p`$ define

```math
W(J,r)=\sum_{\substack{U\subseteq O,\ x(U)=-x(J)\\ |U|\equiv r\pmod p}}(-1)^{|U|}
  \quad\text{in }\mathbb F_p.
```

This is represented by a polynomial of total degree at most $`h-2`$ in the indicators of $`J`$ and the variable $`r`$. In fact the three projection constraints and the length constraint have a joint indicator of degree at most $`4(p-1)`$, using a factor $`1-L^{p-1}`$ for each linear equation $`L=0`$. Alternation over the $`4p-2-h`$ Boolean indicators of $`U`$ kills every monomial missing any one of those indicators. This leaves degree at most $`h-2`$ in the other variables. A negative bound means the zero polynomial.

Since the augmented odd tuple is zero-sum-free, $`W(\varnothing,0)=1`$. Hence $`h\ge2`$. Restrict for the rest of the argument to $`2\le h\le4`$. Put $`e=|J|`$ and $`b=\lceil e/2\rceil`$. For a nonempty projected zero using exactly these even positions, $`|U|`$ is odd and $`p+1\le |U|+e\le3p-2`$. Thus

```math
|U|\in\{p+2s-2b:1\le s\le p-1\},\qquad
W(J,-2b)=0\quad(J\ne\varnothing).
```

## 3. The exceptional binomial coefficient

We claim that

```math
1+2\sum_{\substack{J\subseteq E\\ |J|\ge3}}(-1)^{|J|}W(J,-2)=0. \tag{1}
```

Interpolate the function $`f(r)=\binom{p+2[r/2]_p}{p}\bmod p`$ by a polynomial of degree at most $`p-1`$. On all Boolean choices of $`U,J`$, consider

```math
\mathbf 1_{x(U)+x(J)=0}\left(\binom{|U|}{p}-f(|U|\bmod p)\right).
```

The binomial counts contained $`p`$-sets and has Boolean degree at most $`p`$. Thus the product has degree at most $`3(p-1)+p=4p-3`$, below the number of variables. Its alternating sum vanishes.

The empty choice contributes $`-1`$. At a nonempty projected zero, write $`|U|=p+2s-2b`$ as above. If $`s\ge b`$, the binomial in $`f`$ has exactly the same upper argument as the first binomial. The only remaining case is $`s=1`$, $`b=2`$. Here $`e\ge3`$ and $`|U|=p-2`$, whereas $`f`$ uses the argument $`3p-2`$. The difference is $`-2`$ in $`\mathbb F_p`$ by extracting the coefficient of $`z^p`$ in $`(1+z)^{3p-2}=(1+z^p)^2(1+z)^{p-2}`$ over this field. For these $`J`$, residue $`-2`$ picks out precisely this exception. Summing the contributions with sign $`(-1)^{|U|+|J|}`$ gives (1).

When $`h=2`$, (1) is impossible. When $`h=3`$, $`W(J,-2)`$ is affine in the indicators and vanishes on singletons and pairs, so it vanishes identically. This also contradicts (1). Hence $`h\ge4`$.

## 4. Exactly four even positions

Suppose $`h=4`$. Put $`c=W(\varnothing,-2)`$. The polynomial $`W(J,-2)`$ has degree at most two and vanishes for $`e=1,2`$. Values at the empty set, singletons and pairs determine a multilinear quadratic, giving

```math
W(J,-2)=c(e-1)(e-2)/2.
```

Equation (1) now says $`1+2(-4c+3c)=0`$, so $`c=1/2`$. For $`J=\varnothing`$, residue $`-2`$ requires $`|U|=3p-2`$. For each triple $`J`$, the same residue requires $`|U|=p-2`$. The indicated values of $`W`$ are nonzero, proving both existence statements.

The entire polynomial is determined. The difference between its values at $`r=-4`$ and $`r=-2`$ is affine in the indicators. Since $`W(J,-4)`$ vanishes for $`e=3,4`$, we obtain $`W(J,-4)=c(e-3)(e-4)/2`$. Indeed the proposed difference is affine and the four triples and the full set are affinely independent. Two such slices determine the polynomial up to a constant multiple of $`(r+2)(r+4)`$. Using $`W(\varnothing,0)=1`$ gives

```math
W(J,r)=1+\frac{e(e+1)}4+\left(1+\frac e2\right)r+\frac38r^2. \tag{2}
```

Finally, in the coefficient argument of §2 replace $`-x(J)`$ by an arbitrary target $`y\in\mathbb F_p^3`$. It gives $`W(J,r)=F(-x(J),r)`$ for a polynomial $`F(y,r)`$ of total degree at most two. The coefficient of $`r`$ has the form $`a+\ell(y)`$ with $`\ell`$ linear. Comparing the empty set and each singleton in (2) gives $`\ell(-x_i)=1/2`$ for every $`i\in E`$. Thus all four projections lie on the affine plane $`\ell(x)=-1/2`$, which avoids the origin. This conclusion requires no spanning assumption on the four projections.

The [finite check](check_moments.py) builds the linear systems over the integers in the squarefree monomials in $`J`$ times powers of $`r`$ of total degree at most $`h-2`$. For $`h=2,3`$ it finds full-column minors of the augmented systems of absolute values one and two. For $`h=4`$ the coefficient determinant has absolute value $`512`$, and eight times (2) gives an exact integer solution after scaling the right side by eight.
