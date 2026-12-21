# From hits to two torus coordinates

[Theorems](README.md) · [Fourier estimate](harmonics.md) · [Returning to slices](completion.md)

## 1. Preliminary restrictions

Write $`\lesssim_*`$ for an estimate allowing a factor $`H^{o(1)}=N^{o(1)}`$ and $`\asymp_*`$ for two such bounds. All ordinary implicit constants may depend on the fixed parameters. Use the notation of [the results](README.md#1-results), taking $`F_{i,v}=1`$ for Theorem 1. Round the error intervals out to a fixed fine mesh, preserving symmetry in Theorem 1. It suffices to treat any one group of three fixed intervals $`I_i`$ and add over the resulting products of sublists. The upper bounds so obtained sum to the product with rounded intervals, and one can let the mesh tend to zero afterwards. Empty lists or intervals are harmless. Write $`\Phi=\prod_i 1_{I_i}`$.

At any two labels $`v_i,v_j`$ with $`b=(v_i,v_j)`$ the hits at distinct centers have a displacement

```math
l=(v_i n_j-v_j n_i)/b,\qquad 0<|l|\ll H/b.
```

Each such $`l`$ costs $`O(b/(N^2H))`$ in probability, since its numerator pairs form one class modulo $`\mathbb Z(v_i/b,v_j/b)`$, giving $`b`$ intervals per period. In particular the total is $`O(1/N^2)`$, and imposing $`d\mid l`$ gives $`O(1/(dN^2))`$. We will use this with the score bound on completions of a fixed pair.

Discard the following sets at total expected cost $`o(1)`$. All growing subpower cutoffs below can be taken successively, each sufficiently large relative to the previous ones, the given coordinate bounds and the maximum number of divisors of an integer of the polynomial sizes in use.

* Clear $`z_v=J_v/b_v`$ using its least positive denominator. Exclude labels with an axial $`J_v`$ or with coordinate gcd greater than a sufficiently large subpower. The axes cost $`O(D^2(L_1+L_2))=o(N)`$ labels. The number with two nonzero coordinates and gcd above $`B`$ is $`O(D^3 N/B)`$ by summing over common divisors.
* Discard pairs with $`b>G_0`$ for a sufficiently large subpower $`G_0`$. For each first label enumerate its divisors $`b`$. The second must have $`s\cdot J_v=0\bmod b`$. The count per denominator is $`O(D^2 N/b+D(L_1+L_2)+1)`$, by first imposing $`(s_1,b)\mid J_{v,2}`$ and then a class on $`J_{v,1}`$ modulo $`b/(s_1,b)`$.
* Discard hits with $`(v_i,n_i)>B_1`$ for a sufficiently large subpower $`B_1`$. Each possible gcd $`c\mid v_i`$ divides $`bl`$, hence costs $`O(b/(cN^2))`$ at a fixed pair. This proves the assertion on summing divisors with $`b\le G_0`$.

We may also restrict the unimodular lattice

```math
\big\{(j/L,N(s\cdot j\,t-n)): j\in\mathbb Z^2,\ n\in\mathbb Z\big\}
```

to shortest length at least $`1/B_2`$ for a still larger subpower. The exceptional probability is $`O(B_2^{-3})`$ by the first moment. The generator $`K=(s_2,-s_1)`$ of the kernel of $`s`$ has $`\|K\|_L\asymp H`$, so every nonzero candidate horizontal vector has nonzero speed and a uniform ordinary phase.

On the retained hits there are at most $`B_1`$ labels at a center in one role. Indeed $`v_i`$ is $`(v_i,n_i)`$ times the reduced denominator there. The sum of scores is bounded by a constant times $`B_1^2`$ times the square of the number of distinct centers of hits in a fixed enclosing interval on the combined list. The [distinct-center moment bound](../distinct-tails/README.md#1-the-bound) of order $`5/2`$ and Hölder make the exceptional cost $`O(B_1^2 B_2^{-3/5})`$.

## 2. Removing the zero determinant

For a triple write $`v=(v_1,v_2,v_3)`$, $`g=(v_1,v_2,v_3)`$ for its gcd, $`w=v/g`$, $`h=H/g`$, $`x=v/(NH)`$. For the numerator vector $`n`$ put $`m=w\times n`$. Then $`v\cdot m=0`$, $`|m|\ll h`$ and

```math
\sum_i m_i z_i \in \mathbb Q K, \qquad z_i=z_{v_i}.
```

The part with zero sum here costs $`o(1)`$. Indeed the three rows $`(z_i,n_i)`$ are then dependent since $`m\ne0`$. Clear each denominator, and use the real invertible transformation giving the preceding lattice. The three transformed rows have subpower lengths. They have subpower coordinates in an integral basis of the lattice. For example take successive shortest vectors in orthogonal projections, reducing the components along earlier vectors. As in [the reduction in three dimensions](../lift-radial/lifts.md#1-coordinates-and-congruences), all three orthogonalized lengths are $`\gg 1/B_2`$, and their product is one. This bounds both basis and inverse basis by subpowers.

No two rows are proportional, since the centers are distinct. Minors in this basis and the denominator factors thus give an integer relation on the speeds of subpower height. The pair heights $`\max(v_i,v_j)/(v_i,v_j)`$ are at least $`N^{1+\epsilon/2}`$ for large $`N`$. Apply [the subpower relation theorem for scores](../harmonic-projections/README.md) with one sparse role, splitting the lists into a bounded number of pieces when necessary. This proves the claim.

## 3. Inserting the prime test

Take small fixed $`\eta,\delta>0`$. We can require $`|m_i|\ge\eta h`$ for every $`i`$ at cost $`O(\eta)`$ since, at the opposite pair, $`|m_i|/h=b|l|/H`$. Insert into the surviving scores the factor

```math
\sum_{H^\delta\le p\le H^{1-\delta}}
  \frac{\log p}{\log H}
1_{\{p\mid m_1,\ p\nmid m_2m_3\}} \tag{6}
```

over primes. The cost for an upper bound is $`O(\delta)+o(1)`$, with the limit taken first for fixed $`\eta,\delta`$.

In fact at the pair in positions two and three we have $`|m_1|=(b/g)|l|`$. The $`b`$ and $`g`$ are subpower, and $`|l|\ge\eta H/b`$. Start with $`\log |l|/\log H=1+o(1)`$. In counting only first powers, the loss summed over pairs before dividing by $`\log H`$ is $`O(1)`$ by $`\sum_{p,j\ge2}(\log p)p^{-j}<\infty`$, where $`p`$ ranges over primes. Primes outside the range up to $`O(H)`$ cost $`O(\delta\log H+1)`$ by the same displacement bound and [the elementary prime sum](../lift-radial/bands.md#3-descent).

Clear the three horizontal denominators by their lcm $`d`$. We have $`d\sum_i m_i z_i=kK`$ for a nonzero integer $`k`$ by primitivity of $`K`$. Comparing scaled lengths gives $`|k|\lesssim_*1`$. Thus a prime in (6) cannot divide all three components of $`m`$. If it divides $`m_1,m_2`$ then $`p\mid v_3`$ by $`m\cdot v=0`$. If it divides $`m_1,m_3`$ then $`p\mid v_2`$. The primes dividing $`v_2 v_3`$ are fixed at the pair and cost $`o(1)`$ in (6) since $`p\mid l`$ and $`p\ge H^\delta`$. This proves the insertion.

## 4. A positive replacement for masks

For each label put $`F(n)=F_{i,v}(n)`$. By Möbius inversion write

```math
\sqrt{F(n)}=\sum_{e\mid v,\ e\mid n} b_e,\qquad
|b_e|\le \tau(v).
```

Truncate this sum to $`e\le B_1`$ and square. The resulting $`\widetilde F`$ agrees with $`F`$ on all surviving hits and is nonnegative everywhere. Its divisibility expansion uses only $`d_i\mid v_i`$ with $`d_i\le B_1^2`$, by taking lcms, and has absolute coefficient sum at most $`\tau(v)^4`$. Its difference from the full expansion uses only $`d_i>B_1`$. Choose $`B_1`$ large enough also to have $`\max_{v}\tau(v)^{12}/B_1=o(1)`$.

Replace scores by the product of these three masks times the ordinary hit indicators. Retain (6), the condition $`\sum_i m_i z_i\ne0`$, $`g\le G_0`$, the bounds $`|m_i|\ge\eta h`$ and the individual label restrictions. Drop the other cuts by positivity. In particular rank one of the horizontal vectors is impossible in this sum. If all are on one line, their combination along $`K`$ must be zero because the speed functional is nonzero there.

For $`x_i=v_i/(NH)`$ define

```math
K_x(a)=\int_\mathbb R \Phi\left(\frac{x\times a}{|x|^2}+t x\right)dt.
```

On the plane $`x\cdot a=0`$ this is the kernel of the [determinant formula](../wiener-cubics/transfer.md#1-the-speed-scales-and-the-gcd). Use $`K_x^+`$ for the same kernel of a sufficiently large centered cube. We can use a smooth finite tensor sum $`T(x,a)`$ supported on a fixed range $`0<c_\eta\le |a_i|\le C_\eta`$ with

```math
1_{\{\min_i |a_i|\ge\eta\}}K_x(a)
  \le T(x,a)\le K_x(a)+\eta K_x^+(a)\qquad (x\cdot a=0). \tag{7}
```

Indeed $`K_x(a)`$ is continuous on the parameter range by the formula for intersection length of intervals, since the $`x_i`$ stay positive and bounded away from zero. On the plane its support is uniformly bounded. On a larger compact box approximate it by polynomials in $`x,a`$ with a small positive margin. Use smooth product cutoffs, equal to one on the required part of the support. The larger cube gives a uniform positive lower bound for its kernel on the cutoff box. Thus the stated comparison holds. We use $`T(x,m/h)`$ in place of the truncated kernel, dropping the size restrictions.

To see the replacement directly, group numerator vectors modulo $`\mathbb Z v`$ and integrate over a period. The mask and the restrictions on $`m`$ are constant on this class. The error vector $`y=N(tv-n)`$ runs along the line $`-x\times y=m/h`$ at parameter rate $`N^2H`$. The integral on this class without the mask is therefore $`K_x(m/h)/(N^2H)`$, to which (7) applies.

## 5. Dividing the labels

Only now expand the masks. At divisors $`d_i\mid v_i`$ in that expansion write

```math
\begin{gathered}
v_i'=v_i/d_i,\quad n_i'=n_i/d_i,\quad g'=\gcd_i v_i',\quad
h'=H/g',\quad m'=(v'/g')\times n',\\
x_i'=x_i/d_i,\qquad B_i=\prod_{j\ne i}d_j,\qquad
m_i/h=B_i m_i'/h'.
\end{gathered}
```

The numerator classes in use correspond bijectively to $`n'`$ modulo $`\mathbb Z v'`$. Each $`m'\in\mathbb Z^3`$ orthogonal to $`v'`$ has exactly $`g'`$ classes, by the primitive cross-product identity in [the determinant formula](../wiener-cubics/transfer.md#1-the-speed-scales-and-the-gcd). Thus the prefactor is $`1/(N^2 h')`$. The divisibility tests in (6) can be read on $`m'`$, since all factors in the rescaling are subpower.

Group by the three horizontal denominators, $`d_i`$, $`g`$ and $`g'`$. With $`D'`$ the lcm of the three $`b_{v_i}d_i`$, put $`J_i'=D'z_i/d_i`$.

The two conditions $`v'\cdot m'=0`$ and $`\sum m_i z_i\ne0`$ are equivalent to

```math
\sum_i m_i' J_i'=kK,\qquad 0\ne k\in\mathbb Z. \tag{8}
```

The equivalence uses primitivity of $`K`$ and the fact that $`B_i d_i`$ is constant across the three roles. On the support there is a common subpower bound for $`|k|`$ by scaled lengths. We sum over all nonzero $`k`$ up to this bound.

To impose $`g`$ exactly, first require $`g\mid v_i`$ in each list. Multiply the three weights respectively by

```math
\sum_{e\mid v_1/g}\mu(e)\xi_e,\qquad
\sum_{e\mid v_2/g}\zeta_e,\qquad
\sum_{e\mid v_3/g}\xi_e\zeta_e,
```

and average over two independent families of independent uniform signs. Only equal indices survive, giving the indicator by Möbius inversion. Do the same independently with $`g',v'`$. We use $`\mu(e)`$ for the Möbius function only in these expansions. The factors are bounded by subpowers uniformly in the signs, with no sum of estimates over all possible $`e`$.

The [Fourier comparison](harmonics.md) applies term by term to (8) with tensor weights $`T(x,(B_i m_i'/h')_i)`$. All losses from the number of groups, the size and scaled contents of the $`J_i'`$, the tensor scales and the coefficients of the expansions are subpower. The comparison has a power error. We will restore the exact gcd indicators before using positivity again.
