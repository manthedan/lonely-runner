# Sharp stability of primitive sum exclusion

**Preprint for independent review, 16 December 2026.** AI-assisted companion to [the main paper](README.md). The single-set density
bound for finite cyclic groups is due to
[Eberhard and Mellon, Proposition 5.4](https://doi.org/10.1112/blms.70154).
The emphasis here is on the inverse statement and the size of its
exceptional set.

## 1. Single-set result

In the profinite integers put

```math
S=\{x:2\mid x\ \text{or}\ 3\mid x\}.
```

Call $`X`$ admissible if the pairs $`(x,y)`$ with
$`x,y,x+y\in X`$ and no common prime divisor have measure zero.
Then $`|X|\le2/3`$, with equality only for $`S`$ up to a null set. Define

```math
F(\epsilon)=
            \sup_{\substack{X\ \mathrm{admissible}\\|X|\ge2/3-\epsilon}}
                       |X\setminus S|.
```

We have the sharp asymptotic

```math
\boxed{\displaystyle
              \lim_{\epsilon\downarrow0}
                 \epsilon\log\log\frac1{F(\epsilon)}
                    =\frac{e^{-\gamma}}2 ,} \tag{1}
```

where $`\gamma`$ is Euler's constant. Thus an admissible set loses
essentially all its density by deletions from $`S`$. More precisely,
if $`|X|=2/3-\epsilon`$ then

```math
|X\mathbin{\triangle} S|
   \le \epsilon+2\exp\big(-\exp((e^{-\gamma}/2-o(1))/\epsilon)\big).
```

The same sharp statement holds when taking the supremum only over
finite cyclic groups of orders divisible by six, with primitivity
meaning $`\gcd(x,y,n)=1`$. The upper estimate is uniform in the order. The matching lower estimate concerns the supremum over all such orders.

## 2. Qualitative stability, uniform over all labels

For arbitrary three sets $`X,Y,Z`$ with no positive measure of primitive
solutions to $`x+y=z`$, suppose $`|X|+|Y|+|Z|\to2`$. Write $`G`$ for the
whole group and $`D`$ for the even labels. Up to permutation, the
triple converges in total symmetric difference to the family

```math
(\varnothing,G,G),\qquad (D,D,G),\qquad (S,S,S). \tag{2}
```

This assertion and the estimates below hold uniformly with any
extra compact abelian factor, with the stated templates pulled back.

Here is the compactness argument in detail. At an odd prime $`p`$, for
binary inputs in the matching theorem, put $`z=1-|E|`$ and assume

```math
|A|+|B|-1-z^{K(p)}\longrightarrow0,\qquad
           \eta\le |E|\le1-\eta
```

for fixed $`\eta>0`$. Pass to a subsequence on which all the masses
$`a_i,b_i,u_i`$ in §3 of that theorem converge. The inequalities
(5), (6), (14), (15) there are closed conditions on these finitely
many scalars, the last with $`G(\max(0,v))`$. The equality argument
of §§4–6 uses only these conditions. Thus in the limit $`u_0=0`$,
the other $`u_i=1`$, $`a_0=b_0=1`$, and at each ordinary residue the
pair $`(a_i,b_i)`$ is $`(1,0)`$ or $`(0,1)`$. Since all limiting masses
are binary, this is convergence in symmetric difference to a
listed equality case along the subsequence.

For the three-set assertion pass to a subsequence on which the
three masses converge. If all limiting masses are zero or one this
gives the first alternative in (2). Otherwise use a set of interior
limiting mass as the translations $`E`$ at two. Permuting and changing
signs in the equation is harmless since the three templates are
invariant under negation. Take limits of the finite arrays as above.
Section 7 of the matching theorem, using (5)–(6) at two, gives
either the second alternative directly or

```math
u_0\to0,\qquad u_1\to2/3,\qquad
       a_0,b_0\to1,\qquad a_1,b_1\to1/3.
```

In the latter case both off-diagonal inequalities at three are
asymptotically sharp. Apply the preceding odd-prime argument at
three to each. One partner on each pair has mass tending to one,
so the other converges to the multiples of three in its odd residue.
The odd translations have the same limit, proving the last
alternative of (2). Every subsequence has such a further subsequence,
which proves convergence to the family. For $`X=Y=Z`$ with
$`|X|\to2/3`$ only the last alternative can occur.

## 3. A lower tail for the measure of primitive partners

Write

```math
W_j(x)=\prod_{p>j,\ p\mid x}(1-1/p),\qquad
              c_j=e^{-\gamma}\prod_{p\le j}(1-1/p)^{-1}.
```

For fixed $`j\ge1`$ and $`a\downarrow0`$,

```math
\Pr(W_j\le a)
                    \le \exp\big(-\exp((c_j-o(1))/a)\big). \tag{3}
```

Indeed for an integer $`s\to\infty`$ we have

```math
(\mathbb E W_j^{-s})^{1/s}
   = \prod_{p>j}\left(1+\frac{(p/(p-1))^s-1}{p}\right)^{1/s}
   \le (1+o(1))\frac{\log s}{c_j}.
```

For $`p\le s`$ bound each factor by $`p/(p-1)`$ and use Mertens'
product formula. For $`p>s`$ the logarithm of the remaining product
is at most $`(e-1)\sum_{p>s}1/(p(p-1))=O(1/s)`$ by convexity.
Now choose $`s=\lfloor\exp((1-\rho)c_j/a)\rfloor`$ for fixed
$`0<\rho<1`$. Markov's inequality bounds the probability by
$`(1-\rho/2)^s`$ for sufficiently small $`a`$. Let $`\rho`$ decrease
to zero. Section 6 provides the needed product formula.

## 4. Proof of the sharp single-set asymptotic

Let $`d=|S\setminus X|`$ and $`e=|X\setminus S|`$. Both tend uniformly
to zero by §2 when $`|X|\ge2/3-\epsilon`$ and $`\epsilon\downarrow0`$.
For almost every $`x\in X\setminus S`$ we have

```math
d\ge W_3(x)/6 . \tag{4}
```

In fact $`x`$ is a unit modulo six. Take $`y\equiv2\bmod6`$ when
$`x\equiv1`$ and $`y\equiv4\bmod6`$ when $`x\equiv5`$. Then $`y`$ is in
$`S`$ and $`x+y\equiv3\bmod6`$. The primitive partners in this
residue have measure $`W_3(x)/6`$. Almost every such pair loses
one of $`y,x+y`$ from $`X`$. The two residues are disjoint and
translation preserves measure, proving (4).

Since $`c_3=3e^{-\gamma}`$, (3) gives

```math
e\le\exp(-\exp((e^{-\gamma}/2-o(1))/d)).
```

Thus $`e=o(d)`$ and $`d\le\epsilon+e\le(1+o(1))\epsilon`$ when $`d>0`$.
If $`d=0`$, (4) gives $`e=0`$. This proves the upper bound in (1).

Conversely let $`m`$ be the product of all primes $`5\le p\le y`$.
Delete from $`S`$ exactly the elements congruent to three modulo
six that are coprime to $`m`$. Add every multiple of $`m`$ coprime
to six. This gives an admissible set. Two added terms share a
factor, and with exactly one addition the other two terms from
$`S`$ would have to be coprime to $`m`$. At least one of them is
odd, necessarily congruent to three modulo six, so was deleted.
Finally a triple entirely in $`S`$ is never primitive.

The added and deleted masses are

```math
e=1/(3m),\qquad
         d=\frac16\prod_{5\le p\le y}(1-1/p)
                \sim\frac{e^{-\gamma}}{2\log y}.
```

Take $`y=\exp((1+\rho)e^{-\gamma}/(2\epsilon))`$ for fixed $`\rho>0`$.
Then $`d<\epsilon`$ for small enough $`\epsilon`$, and $`m\le y^y`$ gives
$`\log\log(1/e)\le(1+o(1))\log y`$. Letting $`\rho\downarrow0`$ proves
the reverse bound. This construction already lives modulo $`6m`$.

## 5. Two related sharp estimates

For a triple of sets and a fixed ordered template from (2), call
the sum of the three masses outside the corresponding sets of the
template its excess. Let $`F_3(\epsilon)`$ be the supremum of the
**least** such excess among all ordered templates, over admissible
triples with $`|X|+|Y|+|Z|\ge2-\epsilon`$. Then

```math
\lim_{\epsilon\downarrow0}
              \epsilon\log\log(1/F_3(\epsilon))=e^{-\gamma}. \tag{5}
```

All templates have the same sum of measures, so minimizing excess
is equivalent to minimizing total symmetric difference. Use §2
and let $`d,e`$ denote the total deletions and additions relative
to a minimizing template. Fix almost any single added element $`x`$.
The other two terms may be taken to be $`y,x+y`$ after sign changes.

* For $`(\varnothing,G,G)`$ we must have $`d\ge W_1(x)`$.
* For $`(D,D,G)`$ an addition is odd and choosing the even partner
  gives $`d\ge W_2(x)/2`$.
* For $`(S,S,S)`$ an addition is a unit modulo six. For either unit
  residue there are two possible residues of $`y`$ in $`S`$ giving
  $`x+y`$ in $`S`$. Since the two other terms have separate deletion
  budgets we obtain $`d\ge W_3(x)/3`$.

In each case (3) gives the constant $`e^{-\gamma}`$ in terms of $`d`$,
and $`d\le\epsilon+e`$ as before. For sharpness take the product $`m`$
of all primes through $`y`$ and the triple

```math
(mG,\{x:\gcd(x,m)>1\},G)
```

on the profinite integers. The nearest template for large $`y`$ is
$`(\varnothing,G,G)`$ and the excess is $`1/m`$. The deletion cost is
$`\prod_{p\le y}(1-1/p)\sim e^{-\gamma}/\log y`$. Choose $`y`$ as in
§4 with this new constant.

For an odd prime $`p`$, take the tested primes to be all primes at
least $`p`$. Use the binary matching theorem with $`0<\eta<1/p`$,
$`\eta\le|E|\le1-\eta`$ and

```math
0\le 1+(1-|E|)^{K(p)}-|A|-|B|\le\epsilon.
```

Define $`F_{p,\eta}(\epsilon)`$ as above by least total excess over
the binary interior equality cases of that theorem. Then

```math
\lim_{\epsilon\downarrow0}
          \epsilon\log\log(1/F_{p,\eta}(\epsilon))=c_p/p. \tag{6}
```

To see this first choose a nearest equality case in total symmetric
difference, which is also a minimizer of excess. By §2 both the
total deletion $`d`$ and total excess $`e`$ are $`o(1)`$. Each added
input or output is in an ordinary residue and has all translations
of residue zero as potential partners. Each added translation is
in an ordinary residue and has a compatible pair of partner residues
because the two other template supports have sizes summing to $`p+1`$
modulo $`p`$. In every case, fixing almost any added label $`x`$ gives
$`d\ge W_p(x)/p`$. Thus $`e\le\exp(-\exp((c_p/p-o(1))/d))`$.
By convexity at $`z=1-1/p`$ the cost of a translation deletion has
first-order coefficient $`K(p)/(p-1)>1`$, and deletions from either
other position cost one. Consequently

```math
\epsilon\ge d-K(p)e/(p-1).
```

This proves one direction of (6). Conversely start from the template
$`E=A=\{x:p\mid x\}`$, $`B=G`$. Take $`m`$ the product of primes in
$`(p,y]`$, delete all elements of $`A`$ coprime to $`m`$, and add to
$`E`$ all multiples of $`m`$ in one fixed ordinary residue modulo $`p`$.
This preserves exclusion and has excess $`1/(pm)`$ and deletion cost
asymptotic to $`c_p/(p\log y)`$. The argument of §4 applies with
this constant.

## 6. The elementary product estimate

For convenience here is a derivation of the Mertens formula used
above. Write $`\Lambda(p^k)=\log p`$ for $`k\ge1`$ and $`\Lambda(n)=0`$
otherwise. We have $`\sum_{n\le x}\Lambda(n)=O(x)`$ by dyadic summation
of

```math
\sum_{m<n\le2m}\Lambda(n)
                         \le\log\binom{2m}m\le2m\log2 .
```

Indeed, each prime power in the indicated interval contributes
its logarithmic weight to the first bound by the factorial valuation
formula. Expanding $`\log\lfloor x\rfloor!`$ gives

```math
\sum_{n\le x}\Lambda(n)\lfloor x/n\rfloor=x\log x+O(x),
  \qquad \sum_{n\le x}\frac{\Lambda(n)}n=\log x+O(1).
```

Partial summation therefore yields

```math
B(x)=\sum_{2\le n\le x}\frac{\Lambda(n)}{n\log n}
                =\log\log x+C+O(1/\log x)
```

for a constant $`C`$. For $`t>0`$ the Euler product gives

```math
\log\zeta(1+t)
    =t\int_1^\infty B(x)x^{-1-t}\,dx
    =\log(1/t)+C+\int_0^\infty e^{-v}\log v\,dv+o(1)
```

as $`t\downarrow0`$, by $`v=t\log x`$. The integral on $`1<x<2`$
of the substituted asymptotic main terms costs $`O(t)`$ and the
remaining error tends to zero by bounded convergence after this
substitution. Since $`\zeta(1+t)\sim1/t`$ by integral comparison,
$`C=-\int_0^\infty e^{-v}\log v\,dv=\gamma`$. The last identity
also follows by replacing $`e^{-v}`$ by $`(1-v/n)_+^n`$, integrating
and taking limits. Finally

```math
-\log\prod_{p\le x}(1-1/p)=B(x)+o(1)
```

by absolute summability of the omitted higher prime powers.
This gives the desired product formula.
