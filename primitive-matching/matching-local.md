# Pointwise matching and rigid equality for integer sum tests

**Preprint for independent review, 16 December 2026.** AI-assisted companion to [the main paper](README.md). This transfers the
[sharp matching theorem](README.md) and its
[stability estimates](matching-stability.md) to a.e. coprime
sum tests on integers. Only conditional densities in ordinary
arithmetic progressions are used. In particular this gives
pointwise statements on prescribed rays by an elementary argument.

## 1. Statement

For $`i=1,2,3`$ take sets $`V_{i,N}`$ of positive integers. At each position, an element of its corresponding set is a hit and an absent element is a hole. Let $`\Omega`$ be an open subset of the positive quadrant. Suppose that on each compact subset of $`\Omega`$ only $`o(N^2)`$ pairs of coprime positive integers $`u,v`$ have $`(u/N,v/N)`$ in the subset and holes at all three positions $`u,v,u+v`$, respectively.

Pass to a common subsequence on which the measures

```math
\frac{m}{N}\sum_{\substack{a\in V_{i,N}\\a\equiv r\pmod m}}\delta_{a/N}
        \ \longrightarrow\ f^{(i)}_{r,m}(x)\,dx
```

converge against compactly supported continuous functions for every fixed residue class and every role. Such a subsequence exists by local boundedness and diagonal selection. Comparison with the full progression gives densities between zero and one. They are coherent under refinement by averaging over the lifts of each class. Take their Lebesgue representatives at the common points of differentiation, where these identities persist.

Fix three positions $`x,y,x+y`$ at simultaneous Lebesgue points of
all limiting progression densities, with $`(x,y)\in\Omega`$.
Choose residue classes $`r,s,r+s`$ modulo any fixed $`m`$ with
$`\gcd(r,s,m)=1`$. Let $`f_1,f_2,f_3`$ be the three limiting occupied
fractions in these classes at their respective positions, using the functions $`f^{(i)}_{r,m}`$ at the indicated residues and arguments. Write $`P`$ for the least prime not
dividing $`m`$. Then

```math
f_i+f_j+f_k^{K(P)}\ge1,\quad
              K(P)=\log P/\log(P/(P-1)) \tag{1}
```

for every permutation of the three indices. This holds almost
everywhere along any fixed ray $`y=\alpha x`$, $`\alpha>0`$, in the region, since the three
positions are simultaneously Lebesgue points there.

At equality with $`0<f_k<1`$ the following descriptions hold for
the three sets of holes in those classes, up to zero conditional
density.

* The holes at position $`k`$ are precisely the multiples of $`P`$.
  All three positions have holes on the multiples of $`P`$.
  In the other residue classes at $`P`$, each position is
  deterministic. For each compatible pair of nonzero residues at $`i,j`$
  summing with the appropriate signs to zero modulo $`P`$, precisely
  one position is a hole.
* If $`P=2`$ and $`3\nmid m`$, there is the additional possibility
  that all three sets of holes are the labels divisible by two
  or three.

Thus at $`m=1`$ we obtain $`f_1+f_2+f_3\ge1`$ with equality only at
permutations of $`(1,0,0)`$, $`(1/2,1/2,0)`$ or $`(1/3,1/3,1/3)`$.
In the middle case the half-occupied classes are occupied on odds,
and in the last case each is occupied on the units modulo six.

## 2. Only a first-digit martingale is needed

Let $`W`$ be the product of $`m`$ and all primes $`\le Q`$ not already
dividing $`m`$. In any primitive lift of our three classes modulo
$`W`$, write $`a,b,d`$ for the corresponding three hole fractions.
For every ordering of the three positions,

```math
d(a+b-1)\le1/Q. \tag{2}
```

Indeed take the position of density $`d`$ as a parameter in an
interval of radius $`\lambda hN`$, vary the position of density $`a`$
in an interval of radius $`hN`$, and determine the third position
by the linear equation. It lies in the interval of radius
$`(1+\lambda)hN`$ at its target. Normalize the count by
$`\lambda(2hN/W)^2`$. Let $`N\to\infty`$, $`h\downarrow0`$ and
$`\lambda\downarrow0`$ in that order. By the union bound, injectivity
for fixed parameter, and the Lebesgue point assumption, the lower
limit of the number of triples of holes is at least $`d(a+b-1)`$.
Primitive exceptions vanish by hypothesis. Counting possible
common prime factors outside $`W`$ costs at most

```math
\sum_{Q<p\le O(N)} (2\lambda hN/(Wp)+1)(2hN/(Wp)+1)
                    \le \lambda(2hN/W)^2/Q+o(N^2)
```

before normalization, by the Chinese remainder theorem. This
proves (2).

The conditional hole densities converge by martingale convergence
on the product of first digits at primes outside $`m`$. Lift the
three limits to functions $`H_i\in[0,1]`$ on the product of the
corresponding prime-adic groups. They have means $`1-f_i`$. Passing
to the limit in (2) gives, for almost every primitive triple
$`(x_1,x_2,x_3)`$ with $`x_1+x_2=x_3`$,

```math
H_k(x_k)>0 \quad\Longrightarrow\quad
                          H_i(x_i)+H_j(x_j)\le1 \tag{3}
```

for every permutation. The signs of the terms can be changed
as needed by reflections. All coordinate projections have the
correct Haar law, so null exceptional sets in the martingale
limit do not matter. Apply the matching theorem with translations
$`E=\{H_k>0\}`$ and the other two functions as the two inputs.
Since $`1-|E|\le f_k`$, this gives (1).

## 3. Equality and quantitative stability

At equality in (1) the distinguished function $`H_k`$ is the
indicator of its support. The matching theorem gives the two
possibilities in §1 except that it initially allows complementary
fractional constants in ordinary residues of the first case.
If both constants were positive, apply (3) with one of them as
the distinguished position and $`H_k=1`$ in the zero residue.
The other constant must vanish. The set of compatible primitive
triples in these residues has positive measure since
$`\prod_{q>P}(1-q^{-2})>0`$.

For $`m=1`$ let $`\epsilon=f_1+f_2+f_3-1`$. The quantitative conclusion
is especially simple. For $`\epsilon\downarrow0`$, some ordered
template $`(T_1,T_2,T_3)`$ from the three cases in §1, now expressed
as hole sets, satisfies

```math
\sum_i |\{H_i>0\}\setminus T_i|
                 \le\exp\big(-\exp((e^{-\gamma}-o(1))/\epsilon)\big).
 \tag{4}
```

Thus conditional limiting hole mass outside the template obeys
the same bound. The estimate controls even the support of positive
hole density in the product of first digits.

Indeed the application of the matching theorem at each position
gives $`|\{H_i>0\}|-\int H_i\le\epsilon`$. Thus the three sets
$`\{H_i>1/2\}`$ differ in total $`L^1`$ from the functions $`H_i`$
by at most $`3\epsilon`$, and exclude primitive triples by (3).
Qualitative stability gives convergence to the template family.
With a close template chosen let

```math
d=\sum_i\int_{T_i}(1-H_i),\qquad
             e=\sum_i|\{H_i>0\}\setminus T_i|.
```

Then $`d,e=o(1)`$ and $`d\le\epsilon+e`$. For almost any added label
of positive hole density, every admissible pair of partners in
the other two template supports must have combined deficit at
least one by (3). Integrating gives exactly the three partner
bounds in §5 of [the stability proof](matching-stability.md).
This proves (4).

For odd $`P`$, keep $`m`$ fixed, fix $`\eta>0`$ and take $`\eta\le f_k\le1-\eta`$. If
$`f_i+f_j+f_k^{K(P)}=1+\epsilon`$ with $`\epsilon\downarrow0`$, the
same conclusion holds with the first template in §1 and constant

```math
\frac{e^{-\gamma}}{P\prod_{q\le P}(1-1/q)}
```

in place of $`e^{-\gamma}`$. One may improve it by omitting from
the partner test the primes $`q>P`$ dividing $`m`$.

Here are the details needed for fractional input functions.
First $`|\{H_k>0\}|-\int H_k=O_\eta(\epsilon)`$ by (1) with the
actual support as translations. The average of the matching
deficiencies for simultaneous complementary layers of $`H_i,H_j`$
is at most $`\epsilon`$. Thus the translation set converges in
measure to the multiples of $`P`$, by taking a good layer and using
odd-prime qualitative stability. The two partner means at ordinary
compatible residues tend to complementary values on passing to
subsequences. Indeed almost every layer up to a set of parameters
of measure $`o(1)`$ is close to some binary template, and all such
templates have the asserted complementary sums. At the zero
residue both partner means tend to one. At each ordinary pair of
residues, let the two limiting occupation fractions be $`a,1-a`$.
Apply (1) at modulus $`mP`$ with the first of these distinguished,
and the third position at the zero residue, of limiting occupancy
zero. This gives $`a^{K(P')}+1-a\ge1`$ for the next omitted prime
$`P'>P`$. Thus $`a=0`$ or $`1`$. We have obtained qualitative convergence
of the functions to binary templates. With $`d,e`$ as above, the
proof of (6) in the stability note applies using (3) for the
partner estimates. It gives $`e=o(d)`$ from $`d=o(1)`$ and then
$`d\le\epsilon+K(P)e/(P-1)`$ by convexity. This proves the stated
quantitative conclusion.
