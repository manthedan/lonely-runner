# A sieve on the two denominators

[Main results and proof index](README.md)

## 1. Counting with local restrictions

Here are two elementary sampling rules. All bounds permit fixed powers of $`\log N`$ in the mesh sizes. The arithmetic variables are as follows.

* One, two or three independent integers in intervals of length at least $`N/(\log N)^A`$, with $`A`$ fixed.
* A pair of coprime positive integers $`(d_1,d_2)`$ sampled uniformly in an axis-parallel square, or half such a square cut by its diagonal, inside $`[0,Q]^2`$ where $`N\le Q\le N(\log N)^A`$. The side length is at least $`N/(\log N)^A`$. We may also fix the residues of the pair modulo $`m\le N^{o(1)}`$, primitive at every prime dividing $`m`$.

At primes $`p\le z`$ not dividing the fixed modulus, exclude local events with probabilities $`\beta_p\le C_0/p`$ under independent uniform residues in the first case, or uniform nonzero pairs modulo $`p`$ in the second. For fixed $`C_0`$, the probability of avoiding all these events is

```math
(1+o(1))\prod_p(1-\beta_p). \tag{4}
```

If the product is zero the event is impossible. Errors are uniform at fixed bounds. In particular $`D`$ of [the statement](README.md#1-lists-and-theorems) is at most a fixed power of $`\log N`$. We use $`\sum_{u<p\le u^2}1/p\ll1`$ for $`u\ge2`$ by dyadic summation of the elementary binomial bound $`\sum_{j<p\le2j}\log p\le 2j\log2`$ for integers $`j\ge1`$. Thus $`\sum_{p\le z}1/p=O(1+\log\log z)`$ for $`z`$ large.

For a squarefree $`q\le N^{1/10}`$ composed of tested primes the intersection of all the excluded events at $`p\mid q`$ has probability $`\prod_{p\mid q}\beta_p`$ up to $`O(N^{-1/2})`$. For independent integers use direct residue counting modulo $`q`$. For the coprime pair the count in any one permitted residue pair modulo $`h=mq`$ is

```math
\frac{\operatorname{area}}{h^2}
\prod_{p\nmid h}(1-p^{-2}) + O(Q\log(2Q)).
```

Indeed insert $`\sum_{r\mid(d_1,d_2)}\mu(r)`$, with $`\mu`$ the Möbius function. For $`r\le Q`$ coprime to $`h`$ the residue count uses mesh $`rh`$ with error $`O(1+Q/(rh))`$ by covering the boundary, and noncoprime $`r`$ cannot occur. The omitted main tail also fits the error. The relative error is $`O(N^{-1/2})`$ even for a single permitted pair, by the area lower bound and the modulus range. Thus all permitted pairs have asymptotically equal weights with this error, giving the assertion by the Chinese remainder theorem. This also proves uniformity on the primitive residues at the fixed modulus before they are specified.

## 2. Keeping the accumulated modulus small

It suffices to treat positive products. Include the finitely many primes $`p\le2C_0+2`$ exactly. For the rest split into groups

```math
z^{2^{-j-1}}<p\le z^{2^{-j}},
  \qquad j=0,1,\ldots.
```

Use only groups with tested primes. In group $`j`$ write $`M_j`$ for the number of excluded events occurring. Approximate $`P_j=1_{\{M_j=0\}}`$ above by the even inclusion-exclusion sum $`U_j`$ through order $`2(J+j)`$ and below by the next odd sum. Their difference is

```math
V_j=\binom{M_j}{2(J+j)+1}.
```

Take an integer $`J\to\infty`$ slowly enough that $`z^{20(J+1)}\le N^{1/10}`$. We have

```math
0\le\prod U_j-\prod P_j
  \le\sum_j V_j\prod_{k\ne j}U_k.
```

Multiply throughout by the exact initial indicator. Every term in the expansions uses a squarefree modulus at most $`N^{1/10}`$ since $`\sum_j2^{-j}(2(J+j)+1)=4J+6`$. Each modulus occurs at most once per product. The errors of §1 summed over these moduli and the $`O(1+\log\log z)`$ products are negligible even relative to (4), whose positive product is at least an inverse power of $`\log N`$ by §1.

It remains to compare in the independent prime model. Each group has total excluded probability sum bounded by a constant $`C_1`$ and survival probability at least $`e^{-2C_1}`$. Moreover

```math
\mathbb E V_j\le C_1^{2(J+j)+1}/(2(J+j)+1)!.
```

The sum over all $`j`$ tends to zero. Hence the product of upper expectations differs from the exact product by relative $`o(1)`$, and so does the comparison with the lower bound above. This proves (4).

## 3. Sizes and sparsity

For a fixed subinterval $`I`$ of $`[a,b]`$, (4) gives

```math
|\{v\in V:v/(ND)\in I\}|=N|I|+o(N).
```

The discrepancy is uniform over subintervals, by approximation from a fixed mesh and then refinement. It gives the two raw means in the statement by vertical integration, since the vertical section lengths have uniformly bounded variation. This includes vertical edges by the same interval estimate.

The additive energy counts triples $`v_1,v_2,v_3`$ giving four labels $`v_1,v_2,v_3,v_1+v_2-v_3`$. Each pair of these forms is independent on uniform residues modulo every prime, so the chance that some form is excluded equals $`4b_p/p+O_R(1/p^2)`$. Dropping the interval restriction on the fourth form, (4) bounds the energy by $`O_R((ND)^3D^{-4})=o(N^3)`$ with constants also depending on the fixed interval.

For a positive integer $`d\le D^3`$, (4) applied to the quotient after ignoring all primes dividing $`d`$ gives

```math
|V\cap d\mathbb N|\ll (N/d)\prod_{p\mid d,\ p\le z}(1-b_p/p)^{-1}
  \ll_{R,\epsilon} N d^{-1+\epsilon}
```

for any fixed $`\epsilon>0`$. The last bound follows by treating the bounded primes separately. A pair of reduced height at most $`KN`$ has gcd at least $`aD/K`$. Sum these squared estimates over $`aD/K\le d\le D^3`$ with $`\epsilon=1/4`$, and for $`d>D^3`$ use the trivial bound $`bND/d`$ before squaring. The sum is $`o_K(N^2)`$ as claimed.
