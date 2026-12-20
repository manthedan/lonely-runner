# Short relations at a pair of speeds

[Counting theorem](README.md) · [Checks](checks.md)

This test concerns the factorization of a coefficient and how another coefficient varies across its factors. It allows arbitrary heights of the original speeds.

## 1. Data and result

Take at most $`CN`$ distinct positive integer speeds and a uniform time $`t`$ modulo one. Use returns $`|vt-n_v|\le T/N`$ with $`n_v`$ integral, using a common lift of time. Here $`C,T>0`$ are fixed. Consider ordered triples $`x,y,z`$ of hits at three distinct centers $`n_v/v`$, with $`x\ge y`$. Use the primitive integer normal

```math
(\lambda,\nu,c)\perp (x,y,z),(n_x,n_y,n_z),\qquad c>0.
```

It is unique. Set

```math
g=(x,y),\quad G=(g,z),\quad u=g/G,\quad X=x/g,\quad Y=y/g,
  \quad f=c/u.
```

Then $`f`$ is integral since $`u\mid c(z/G)`$ with $`(u,z/G)=1`$. In particular

```math
\lambda X+\nu Y+f(z/G)=0. \tag{10}
```

Fix $`C_0,\kappa>0`$. For each ordered pair prescribe at most $`N^{o(1)}`$ tests, independently of time. A test has two input lengths $`A,B`$ with $`N^\kappa\le A,B\le 2N^{C_0}`$, a finite set $`Z`$ of integers with

```math
|Z|\le N^{1+o(1)},\qquad |Z+Z|\le N^{o(1)}|Z|,
```

and numerator lists $`r_i,s_j`$ for subsets of $`A/2<i\le A,\ B/2<j\le B`$. Use (1) with these indices and allowance $`N^{o(1)}`$, without any coprimality condition with a modulus. Include arbitrary integer lists $`a_i,b_j`$ on the same domains, and a fixed integer $`h`$ satisfying $`(h,X)\le N^\kappa`$. All subpower bounds are uniform.

**Corollary 3.** The probability of any such triple with $`\max(|\lambda|,|\nu|,c)\le N^{C_0}`$ passing some prescribed test tends to zero. To pass, require $`z\in Z`$ and for some pair of inputs

```math
f=ij,\qquad \nu\equiv h r_i s_j + j a_i + i b_j \pmod X. \tag{11}
```

For example, when $`f`$ has two factors at least $`N^\kappa`$ each, a subpower list of possible values of $`\nu`$ with $`(\nu,X)\le N^\kappa`$ is sufficient. Use dyadic bands for the two factors, put $`r_i=s_j=1`$ and $`a_i=b_j=0`$, and take each prescribed value as $`h`$.

There is no requirement of a power margin between $`X`$ and $`N f`$. The [convex progression test](../convex-steps/README.md#1-statements) treats much more general coefficients given an extra height margin and a more restrictive doubling bound. Here prime $`f`$ is outside the test, as are arbitrary joint choices of the numerator.

## 2. Two facts about the set of labels

**Denominators.** For any positive integer $`g`$, the reduced denominators of $`z/g`$ for $`z\in Z`$ that are at most $`N^{C_0}`$ take only $`N^{o(1)}`$ distinct values.

Take one representative per such denominator. Suppose there are at least $`N^\rho`$ denominators for a fixed $`\rho>0`$. Choose $`0<\gamma<\rho/(2C_0)`$, and maximize $`D^\gamma`$ times the number divisible by $`D`$, over positive integers $`D`$. Retain the corresponding representatives and multiply their fractions by $`D`$. The resulting distinct denominators form a set $`E`$ of size at least $`N^{\rho/2}`$, and for every positive integer $`h`$ at most the fraction $`h^{-\gamma}`$ are divisible by $`h`$.

Fix $`k>4/\rho`$ integral, and choose a sufficiently small fixed $`\zeta>0`$. A proportion tending to one of ordered $`k`$-tuples from $`E`$ have all pair gcds at most $`N^\zeta`$, by summing the divisibility bound over divisors of one denominator and using the divisor bound. If the sum of the corresponding scaled fractions has reduced denominator $`l`$, then

```math
e_i/(e_i,l)\mid\prod_{j\ne i}(e_i,e_j),\qquad e_i\in E.
```

Indeed $`e_i`$ divides the least common multiple of $`l`$ and the other denominators, by isolating the summand. Thus for a given sum each $`e_i`$ has at most $`N^{(k-1)\zeta+o(1)}`$ choices, since $`l\le N^{kC_0}`$. The number of distinct sums is at least $`N^{k\rho/2-k(k-1)\zeta-o(1)}`$. Yet all are in $`(D/g)\cdot(k Z)`$, where $`kZ`$ denotes a sum of $`k`$ copies. This has size at most $`N^{1+o(1)}`$ by Plünnecke–Ruzsa, a contradiction.

**Images of subgroups.** Let $`J`$ be any subgroup of the integers and $`\phi`$ any homomorphism on $`J`$. The image of $`Z\cap J`$ is contained in a set of size at most $`N^{1+o(1)}`$ with doubling constant $`N^{o(1)}`$. We can suppose the intersection nonempty. Put $`D=(Z-Z)\cap J`$, a set whose translate by a member of the intersection contains $`Z\cap J`$. Its size is at most $`N^{o(1)}|Z|`$. If $`t`$ is the number of classes of $`J`$ meeting $`Z`$, the largest class gives $`|D|\ge |Z|/t`$. We have $`t|D+D|\le |Z+D+D|\le |3Z-2Z|`$. Thus $`D`$ has subpower doubling. So does $`\phi(D)`$, since adding the largest fiber of $`D`$ to $`D+D`$ gives

```math
|\phi(D)+\phi(D)|\,|D|/|\phi(D)|\le |3D|.
```

## 3. Counting possible denominators at a pair

First discard triples with $`\max(x,y,z)/G>N^{2C_0+5}`$. Their probability here is $`o(1)`$. Indeed there is at most one primitive normal of the prescribed size on the speeds up to sign, by taking a cross product. Its height is at least $`f\ge N^{2\kappa}/4`$ on the event. Choose one witnessing triple at each successful time and apply the [central score estimate for arbitrary heights](../central-unbounded/README.md#2-a-raw-estimate), with all completion caps one. This is the [usual normalization](../relative-digits/progressions.md#1-normalization).

For each remaining pair the nonzero integer $`D_{xy}=Xn_y-Yn_x`$ is divisible by $`f`$. This follows by taking the cross product of the primitive vector $`(x,y,z)/G`$ with the numerator vector, an integral multiple of the primitive normal. Its last coordinate is $`uD_{xy}`$. Hence

```math
f\le |D_{xy}|\le 2TX/N,\qquad
X\le N^{2C_0+5}. \tag{12}
```

At this pair each specified $`f`$ costs probability $`O_T(1/(N^2 f))`$. In fact there are at most $`4TX/(Nf)`$ nonzero multiples to test. For fixed displacement the numerator solutions differ by multiples of $`(X,Y)`$ as a vector. The corresponding intervals in time differ by multiples of $`1/g`$, each having length at most $`2T/(Nx)`$.

Fix one test. The denominators lemma of §2 gives only $`N^{o(1)}`$ choices of $`u`$, and thus of $`G`$, since $`u\le c`$. We show there are at most $`AB N^{-\tau}`$ possible values of $`f`$ for some fixed $`\tau>0`$ and all sufficiently large $`N`$. Write $`e=(f,X)`$. The values with $`e>N^{\kappa/2}`$ already cost at most $`AB N^{-\kappa/2+o(1)}`$ in number, by summing over the divisors of $`X`$.

For any smaller $`e`$ write $`e=e_1e_2`$ with $`e_1\mid i,e_2\mid j`$ in (11), in all possible ways, and put

```math
i=e_1 i',\quad j=e_2 j',\quad q=X/e.
```

Both new indices are units modulo $`q`$, since $`(f/e,X/e)=1`$. The new domain bounds $`\lfloor A/e_1\rfloor,\lfloor B/e_2\rfloor`$ are at least $`N^{\kappa/2}/2`$. By (12), $`q\ge N^{1+3\kappa/2}/(8T)`$. Multiplying (10) by $`\bar Y\overline{i'j'}`$ and using (11) gives

```math
h r_i s_j\overline{i'j'}+e_2 a_i\bar i'+e_1 b_j\bar j'
\equiv -e\bar Y(z/G)\pmod q.
```

We did not divide a numerator in this step. The slopes for the new lists are $`e_1\theta,e_2\psi`$ and the two reduced coprimality requirements are inherited from (1). For fixed $`G,e`$ the right side is in the image covered in §2, with $`J=G\mathbb Z`$. The covering set has sumset size at most $`N^{1+o(1)}`$, whereas $`q/(h,q)\ge N^{1+\kappa/2}/(8T)`$. Thus [Theorem 1 with a scalar](README.md#3-deduction-of-theorem-1) applies with a fixed positive exponent. All choices of divisors and $`G`$ cost subpower factors. The asserted saving in the number of values follows, reducing $`\tau`$ if necessary.

Finally $`f>AB/4`$, so the probability bound at this pair summed over the tests is $`o(1/N^2)`$ uniformly. Sum over the pairs to finish the proof.
