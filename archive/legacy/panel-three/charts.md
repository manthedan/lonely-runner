# Ternary charts in a matroid of events

[Results](README.md) · [Repeated sampling](iteration.md)

Let $`M`$ be a finite simple matroid on $`E`$ with events $`A_y`$ on a probability space such that

```math
B_T=\bigcap_{y\in T}A_y,\qquad
\Pr(B_T)=3^{-r(T)}\quad(T\subseteq E). \tag{1}
```

Here $`r`$ is the rank. All event equalities can be taken modulo null sets. An element is in the closure of $`T`$ precisely when its event contains $`B_T`$. A line is a closed set of rank two. A triangle is an ordered triple of different elements on a line. Call a subset line-closed if it contains the third element of any triangle whenever it contains the first two.

**Chart lemma.** For every $`x\in E`$ there exists a line-closed set $`C(x)\subseteq E`$ containing $`x`$ and every point in a triangle with $`x`$, whose restriction is representable over $`\mathbb F_3`$.

This is local to one point. We need no representation of $`M`$ on the whole ground set.

## 1. Completing short lines

We may adjoin events if the conditional probability of the new event given $`B_T`$ is always $`1`$ or $`1/3`$ and its marginal probability is $`1/3`$. Indeed the negative base-three logarithm of the new intersection probabilities has increments zero or one, also for adding an old element to a set containing the new one. For the latter assertion, write the rank of the augmented subset as $`r(T)+d(T)`$ with $`d(T)\in\{0,1\}`$. If $`y`$ is in the old closure of $`T`$, then $`B_{T+y}=B_T`$ and the increment is zero. Otherwise $`d(T+y)\le d(T)`$ by inclusion of events, giving increment zero or one again. A zero increment always persists when the conditioning set is enlarged, by inclusion of events. These are the rank axioms. An event identical to an old one can simply use the old element, keeping the matroid simple.

Each line has at most four elements by [the flat bound](../divisibility-panels/rank.md#2-the-rank-and-its-moments). A line $`L`$ with three elements can always be enlarged to four. Use the event with indicator

```math
1-\sum_{y\in L}1_{A_y}+3\,1_{B_L}.
```

Indeed if two events occur on the line, all three occur. The indicator is one if all or none occur, and its expectation is $`1/3`$. Given $`B_T`$, if all three are forced then the new event is forced. If just one is forced, $`\Pr(B_L\mid B_T)=1/3`$, and the conditional expectation of the display is $`1/3`$. If none is forced, the conditional expectation is $`3\Pr(B_L\mid B_T)`$, hence $`1`$ or $`1/3`$ since adjoining the line raises rank by at most two. This proves the extension rule here. The new event contains $`B_L`$, as required.

Fix $`x`$. First complete all lines of length three through $`x`$. This takes only finitely many additions since a point added this way is on an existing line through $`x`$. We use all full lines through $`x`$ in the resulting system as the initial family.

## 2. Ternary coordinates

For any family of full lines through $`x`$, order the other three elements on each by $`\mathbb F_3`$. On $`A_x^c`$ precisely one of their events occurs on each such line. Indeed they are disjoint there and have conditional probabilities $`1/3`$ apiece. Call the selected indices $`S_i`$.

**Affine law.** Conditional on $`B_T\cap A_x^c`$ whenever this has positive probability, the vector $`S`$ is uniform on an affine subspace of $`\mathbb F_3^d`$ for $`d`$ lines.

To prove this, take any set $`I`$ of lines. An assignment of their indices specifies a set $`Y`$ of elements, one per line. Conditional on $`B_T\cap A_x^c`$ the probability of this assignment is zero if $`T\cup Y`$ spans $`x`$, and otherwise is

```math
3^{-(r(T\cup Y)-r(T))}
  =3^{-(r(T\cup\{x\}\cup Y)-r(T\cup\{x\}))}.
```

The rank in parentheses on the right is independent of the selected representatives because each one together with $`x`$ spans its entire line. It is the rank of $`I`$ in the contraction by $`T\cup\{x\}`$ with one representative retained per line. Hence the assignments on a basis are independent uniform ternary digits. All other coordinates are functions of these digits.

For a nonbasis coordinate, each basis digit either has no effect on it or, with all other digits fixed, acts by a permutation. Indeed, on deleting that digit from the basis, the other coordinate is either in the remaining closure or can be used in place of the deleted digit to form another basis. The first case gives a function of the remaining digits alone, the second a bijection by the uniform basis law. All permutations of $`\mathbb F_3`$ are affine. In a two-variable slice where both digits act by permutations, the three rows are affine permutations whose graphs are disjoint, so their slopes coincide. The same equality is immediate if the second digit has no effect. Thus the slope in each variable is constant and the whole function is affine. This proves the affine law.

## 3. Extending a coordinate

Use $`S`$ from the initial family of Section 1. Its law on $`A_x^c`$ is uniform on an affine space $`V`$ by the case $`T=\varnothing`$ above. Let $`C(x)`$ consist of $`x`$ and every original element $`y\ne x`$ for which there is an affine form $`L_y`$ on $`V`$ such that

```math
A_y\cap A_x^c=\{L_y(S)=0\}\cap A_x^c.
```

Each such form is nonconstant since $`\Pr(A_y\mid A_x^c)=1/3`$. This set includes all original points in triangles with $`x`$.

We can place each such $`y`$ on a full line through $`x`$ by adjoining the two other events

```math
(A_y\cap A_x)\ \cup\ \big(\{L_y(S)=t\}\cap A_x^c\big)
  \qquad(t=1,2). \tag{2}
```

Use the extension rule of Section 1, one event at a time. If $`B_T`$ forces $`A_x`$, the conditional test reduces to that for $`y`$. Otherwise $`\Pr(A_x\mid B_T)=1/3`$. On $`B_T\cap A_x^c`$ the form $`L_y(S)`$ is either constant or uniform ternary by the affine law, still valid using the initial lines after any earlier additions.

* If $`y`$ is in the closure of $`T\cup\{x\}`$, then $`A_y`$ is forced on $`B_T\cap A_x`$. Its conditional probability on $`B_T\cap A_x^c`$ is either one or zero, according as $`y`$ belongs to the closure of $`T`$ or not. Thus $`L_y(S)`$ is constant there. The conditional probability of (2) given $`B_T`$ is one or $`1/3`$.
* Otherwise $`A_y`$ has probability $`1/3`$ given $`B_T`$ and also given $`B_T\cap A_x`$. Hence on $`B_T\cap A_x^c`$ the form is uniform, giving conditional probability $`1/3`$ again.

Taking $`T`$ empty also gives the required marginal. The points on this line are distinct since the three events on $`A_x^c`$ are disjoint there with positive probabilities. They all contain $`A_x\cap A_y`$, so this is indeed a full line. Reuse old events in case of coincidence as in Section 1.

## 4. Closure and representation

Take a triangle $`y,z,w`$ with $`y,z\in C(x)`$. If $`x`$ belongs to this line the claim for $`w`$ follows from the definition of the initial family. Otherwise the two full lines $`xy,xz`$ just obtained are distinct. Their coordinates $`U=L_y(S), W=L_z(S)`$ are independent uniform digits on $`A_x^c`$ by the basis calculation in Section 2.

Conditional on $`A_x^c,U=u,W=v`$, the event $`A_w`$ is either forced or impossible. Indeed the representatives of these two digits, together with $`x`$, span the plane of $`x,y,z`$, containing $`w`$. If the two representatives already span $`w`$, it is forced. If not, adjoining $`w`$ to them spans $`x`$, so it is impossible. Each row and each column of this array contains exactly one forced entry since $`w`$ is independent of each of the two directions after contraction by $`x`$. More explicitly $`x,y,w`$ and $`x,z,w`$ both have rank three, so $`A_w`$ has conditional probability $`1/3`$ given $`A_x^c`$ and either coordinate separately. Thus $`A_w`$ on $`A_x^c`$ is the event $`W=f(U)`$ for a ternary permutation $`f`$. This is an affine equation in $`S`$, proving $`w\in C(x)`$.

Finally represent $`x`$ by the constant form $`1`$ and $`y\ne x`$ in $`C(x)`$ by $`L_y`$, in the vector space of affine forms on $`V`$. For a set $`Y`$ of points other than $`x`$, the rank of the gradients of the forms $`L_y`$, $`y\in Y`$, equals $`r(Y\cup\{x\})-1`$. Indeed their joint support on $`A_x^c`$ has cardinality three to that rank by the affine image description, and three to the latter exponent by Section 2 on the completed lines. Repeated directions use one line, since different coordinates on a single line are related by ternary permutations. The equations $`L_y=0`$ are inconsistent precisely when $`Y`$ spans $`x`$, by (1) and the support on $`V`$. Equivalently the constant form $`1`$ is then in their linear span. Thus ranks with or without $`x`$ agree with those in $`M`$, proving the chart lemma.
