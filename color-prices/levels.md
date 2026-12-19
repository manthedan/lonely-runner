# Three labels from progressions

[Main results and proof index](README.md)

We prove a product upper bound with one possible exception. This bound allows scores on triples that only use a bounded number of completions of each pair at each time. It makes no assertion about unrestricted third moments.

## 1. The obstruction

Use $`G`$ as in [the statement](README.md#1-statement), and designate any subset $`F_*\subset G`$. We use the following possible obstruction along a subsequence. There are weights $`w(x,y,z)`$ on ordered triples of distinct labels in $`G`$, each triple using an element of $`F_*`$, with

```math
0\le w\le N^{-1+o(1)},\qquad \sum w\gg N^2,\qquad
\sum_z w(x,y,z)\le1 \tag{8}
```

and the same last bound in both other orientations. Every positive triple admits a primitive relation $`ax+by+cz=0`$ with $`abc\ne0`$ and $`M=\max(|a|,|b|,|c|)=N^{1+o(1)}`$.

For the proof below we suppose (8) impossible on any subsequence.

## 2. A product bound

In each of three roles assign a sublist of $`G`$, with interval tests on the error $`vt-n_v`$ of length $`O(1/N)`$, possibly depending on both role and label. Use a common real lift of $`t`$. Take either case below.

1. All the intervals are centered at zero.
2. At least one sublist lies in $`F_*`$ and the intervals all lie in $`[-R/N,R/N]`$ with $`R=N^{o(1)}`$.

Give each ordered triple of distinct labels a measurable periodic score $`S\in[0,1]`$ supported on the three hits. Require that at every time and any two fixed labels in any two roles, the sum of scores over completions is bounded by a fixed constant. Then

```math
\sum_{x,y,z}\int S\,dt\le M_1 M_2 M_3+o(1), \tag{9}
```

where $`M_i`$ is the total interval length in role $`i`$. Auxiliary randomness is allowed by averaging first.

We verify the [varying-width argument](../positive-grid/widths.md#3-the-other-triples) where necessary. For a fixed tolerance $`\delta>0`$, a shortest relation longer than $`C_\delta N`$ permits charging the product of the interval lengths, up to $`O(\delta/N^3)`$ per triple. This follows by the same Fourier majorant, translated to the center of each interval separately. The widths may first be normalized by a fixed change of scale.

Otherwise take a shortest primitive relation $`(a,b,c)`$ of height $`M\le C_\delta N`$. Its entries are nonzero and it is unique up to sign for large $`N`$, since all pair heights and $`D=\max(x,y,z)/\gcd(x,y,z)`$ have exponent $`\mu>2`$. Call $`a n_x+b n_y+c n_z`$ the level. In case 1 all nonzero levels together again cost at most the product plus $`O_\delta(1/(ND))`$, by the cited centered slice estimate. The errors have total $`o(1)`$ for fixed $`\delta`$.

## 3. Congruences in displaced intervals

Use any two roles $`y,z`$ and numerators at these hits. Test any primitive linear congruence

```math
B n_y+C n_z\equiv e\pmod d,
  \qquad (B,C,d)=1,\qquad 1\le d\le C_\delta N.
```

For this calculation sample time over any integral period divisible by $`d`$. Then the probability of both hits with this congruence is

```math
O_\delta(1/(dN^2)+1/(N H(y,z)))=O_\delta(1/(dN^2)),
  \qquad H(y,z)=\max(y,z)/(y,z). \tag{10}
```

Indeed there are $`d`$ residue pairs, each tested by two arcs of length at most $`L/(Nd)`$ at time $`t/d`$, for a constant $`L`$. Condition on the faster phase to bound the other probability by $`L/(Nd)+O(1/H(y,z))`$ by grid spacing. For scores invariant under integral shifts of time we may always take such a period.

At any fixed level apply (10) with modulus $`M`$ on the two labels other than one of largest coefficient. By primitivity this bounds the integrated score there by $`O_\delta(1/(M N^2))`$. In case 2 the absolute level is at most $`3MR/N`$. Thus if nonzero levels are present then $`M=N^{1+o(1)}`$ and the sum over them on this triple is at most $`N^{-3+o(1)}`$. If the total such score integral does not tend to zero, multiplying the integrals by a sufficiently small fixed constant times $`N^2`$ gives (8), using the completion bound and (10) at $`d=1`$. This excludes the nonzero-level exception.

## 4. Central scores

Restrict the scores to level zero. Write

```math
w=c_*N^2\int S\,dt
```

with a sufficiently small positive constant $`c_*`$, allowed to depend on $`\delta`$ and the fixed bounds. We have $`w\le1/M`$ and, at fixed $`x,y`$,

```math
\sum_{z:\ d\mid c/u} w(x,y,z)\le1/d,\qquad
u=(x,y)/(x,y,z). \tag{11}
```

Indeed $`u\mid c`$ and $`c/u`$ divides $`(xn_y-yn_x)/(x,y)`$ by the two equations. One can take the cross product of the primitive label vector and the numerator vector, an integral multiple of the primitive relation including possibly the zero multiple. Thus (11) follows from (10) by the completion bound. It holds in all orientations.

If a fixed positive total integral remains, pass to a subsequence and a dyadic height band with total weight $`N^{2-o(1)}`$ and limiting exponent $`h=\lim\log_N M\in[0,1]`$. We first exclude $`h>0`$. In this case fix which coefficient has maximum modulus, say $`c`$. At each pair $`x,y`$, the values $`u`$ under consideration are subpower. For $`d\mid c`$ we have $`d/(d,u)\mid c/u`$, so summing (11) over possible $`u`$ gives a bound $`N^{o(1)}/d`$. At some fixed $`x,y`$ the total weight is at least $`N^{-o(1)}`$, since there are at most $`N^2`$ pairs. Consequently there are $`N^{h+o(1)}`$ distinct $`|c|`$ there, by using the bound at $`d=|c|`$. We may fix one progression containing the third labels while keeping this exponent.

Take $`c>0`$ by changing overall signs. Up to a loss preserving the exponent we have $`(y,c)`$ subpower, by the divisor bound on $`y`$ and counting $`c`$ divisible by each large divisor of $`y`$. Also $`(a,c)\mid y`$ by primitivity. With $`d_0=(x,y)`$, $`X=x/d_0`$, $`Y=y/d_0`$, we have

```math
-d_0a\equiv c X^{-1} z\pmod Y.
```

Now [the modular fraction theorem](../slope-sieve/README.md#1-statements) gives $`\mu\le1+h`$, impossible. Indeed the numerators have exponent at most $`h`$ and gcd with the denominator bounded by $`d_0(y,c)`$. The modular progression for $`X^{-1}z`$ has volume exponent at most one.

It follows that for each fixed $`\eta>0`$ the total weight at $`M\ge N^\eta`$ is $`o(N^2)`$, by taking a band within that range if this fails. Decrease $`\eta`$ to zero slowly. On the remaining uniform subpower range use the following arguments.

* Every fixed height costs $`o(N^2)`$ by $`E(G)=o(N^3)`$. Indeed for a fixed equation Cauchy–Schwarz against the third label and then on the two scaled difference counts gives at most $`\sqrt{N E(G)}`$ solutions. Thus we can assume the minimum height tends to infinity.
* For $`(\log N)^{1/2000}\le\log M=o(\log N)`$ apply [the path estimate](../freeze/README.md#1-the-setting) directly with (11).

* For the smaller growing heights use [small relations](../rescaled-triples/README.md#1-statement). Here is the adjustment for translated intervals. Enlarge each test to an interval of length $`L/N`$ at its own location, retaining its numerator and the original score. Use $`L`$ fixed and sufficiently large. For the conditional distribution in [Pair congruences §1](../rescaled-triples/congruences.md#1-residues-of-the-numerators) the proof uses only the lengths of the two arcs. Namely the probability of each residue pair modulo $`q`$ is $`(L/(Nq))^2+O(L/(NqH(y,z)))`$ before conditioning. Thus the distance from uniform after conditioning is still $`O_L(qN/H(y,z))`$. The pointwise caps and the two central equations are unchanged. All subsequent uses of the hits in that proof go through these congruences and equations, after the same fixed changes of normalization.

This excludes a positive total central integral. Letting $`\delta`$ decrease in §2 proves (9). The conclusion also allows a bounded union of disjoint intervals in case 2 by addition.
