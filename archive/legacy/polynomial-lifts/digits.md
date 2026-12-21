# Interpolation on a dense subset

[Main results and proof index](README.md)

## 1. Digit fibers

In (1)–(2) of the [statements](README.md#1-the-statements), let $`D\ge1`$ bound both degrees. Choose an integer $`h>D`$ so large that $`(2+\xi)(h-D)>2h`$, then fix $`\epsilon>0`$ so small that

```math
(2+\xi)(h-D)>2h+\epsilon h(h-1). \tag{4}
```

Call an edge set dense if it has size $`N^{2-o(1)}`$, and a subset of a box dense if its relative size is $`N^{-o(1)}`$. We may work along subsequences throughout. For the lifting theorem, a failure along some sequence gives a fixed power loss in the maximum number of lifted edges along a subsequence. Indeed if a polynomial-height lift were given with larger height exponent, on a connected rectangle with anchor row and column one can take products and quotients of at most two edge ratios. The [rectangle argument](../marker-lifts/README.md#2-dense-restrictions-and-integral-extension) retains a dense family and bounds these heights by $`N^{2+o(1)}`$.

Choose one parameter per column. Translate each interval of the box to start at zero and pass to limiting exponents for its lengths. Freeze all sides with exponent zero at a cost $`N^{o(1)}`$ in edges. For each remaining length $`L=N^{a+o(1)}`$ split its parameter into $`k`$ digits to base $`\lceil L^{1/k}\rceil`$ for a fixed $`k`$ with $`a/k<\epsilon`$. Use the whole enclosing box, leaving new cells vacant. Its volume is $`N^{1+o(1)}`$ by the number of surviving distinct columns and the bound on the original volume. Each new side has length between $`N^\delta`$ and $`N^\epsilon`$ for some fixed $`\delta>0`$. The map from digits to old parameters is affine, so (2) has the same degree bound.

Fix one row and all digits except one, denoted $`t`$. On the available edges write $`B_t,C_t`$ for their entries. Form the matrix with one row per available $`t`$, with entries

```math
(B_t t^a,C_t t^a)_{0\le a<h}.
```

Every determinant of order $`2h`$ is divisible by $`M^{h-D}`$. Indeed for $`p^e\Vert M`$ the coefficient vectors for the $`h-D`$ relations

```math
t^k(y_i G(t)B_t-F(t)C_t)\equiv0\pmod{p^e},
  \qquad 0\le k<h-D,
```

are independent modulo $`p`$. On the $`B`$ columns they represent distinct shifts of the same nonzero polynomial over the field, since $`G(t)`$ is a unit at any available cell. Complete these column combinations to an invertible transformation modulo $`p`$ and take integral representatives. Each transformed determinant gains $`p^{e(h-D)}`$, and the transformation has determinant prime to $`p`$.

By expansion the absolute value is at most $`N^{2h+\epsilon h(h-1)+o(1)}`$. Thus (4) gives rank below $`2h`$. On fibers of at least $`2h`$ entries there is a rational function of degree less than $`h`$ agreeing with $`B_t/C_t`$ except at most $`h-1`$ entries. Indeed a kernel vector gives $`Q(t)B_t=P(t)C_t`$, with $`P,Q`$ of degree less than $`h`$ and $`Q\not\equiv0`$, by the bound on roots. The coefficients can be taken integral of polynomial magnitude by fixed-order minors.

## 2. From fibers to a box

**Lemma.** Consider rational entries of polynomial height on a dense subset of a box as above. Suppose the rank conclusion of §1 holds in each coordinate fiber. On a dense subset the entries admit one rational expression $`P(x)/Q(x)`$ of bounded degree with integral coefficients of polynomial magnitude and $`Q(x)\ne0`$.

All bounds on degrees and height exponents are uniform in the entries, and the density assertion is uniform given a lower bound $`N^{-o(1)}`$ for the input density. As usual, failure of uniformity would give a counterexample sequence. Deleting entries preserves the rank condition.

Induct on dimension, starting with §1 in dimension one. Write the last digit as $`t`$ and the prefix as $`x'`$. Let $`T`$ be the last length and $`\tau=N^{-o(1)}`$ the density. At least a $`\tau/2`$ fraction of prefixes have at least $`\tau T/2`$ entries. In each such last fiber take a rational function from §1 and retain only entries where it represents the given value with nonzero denominator. At least $`\tau T/3`$ remain for large $`N`$.

Choose $`2h`$ distinct anchors $`t_1,\ldots,t_{2h}`$ uniformly on the last side. Each retained prefix has probability at least $`(\tau/4)^{2h}`$ to contain them all, so fix anchors shared by a dense family of these prefixes. Apply induction to the entries at each anchor successively on the current prefixes. The restrictions remain dense. We now have expressions $`R_l(x')`$ for all $`2h`$ anchor values on common prefixes.

Solve the linear equations

```math
Q(t_l) R_l(x')=P(t_l),\qquad 1\le l\le 2h,
```

in the coefficients of two polynomials of degree less than $`h`$ in $`t`$. At each prefix the system has rank below $`2h`$. Choose a maximal invertible minor and one free column, and use the same choices on a dense family by pigeonholing. Set the corresponding free variable to one and all others free to zero. Solving with that minor gives coefficients rational in $`x'`$, of bounded degree and polynomial height. The equations hold on these prefixes because at each one the chosen rows span the system there. In particular $`Q`$ does not vanish identically in $`t`$ at any such prefix.

Cross multiplication with the originally selected last-fiber expression gives a polynomial in $`t`$ of degree at most $`2h-2`$ vanishing at every anchor. Thus the expressions agree wherever both are defined. Removing at most $`h-1`$ further entries from each of the selected dense fibers suffices. Clear the finitely many coefficient denominators, which are nonzero on the chosen prefixes, to prove the lemma.

## 3. Application by rows

Keep rows with at least half the average degree, so the hypothesis of the lemma holds uniformly on these rows. Apply it separately to obtain polynomials $`P_i,Q_i`$ and a dense family of edges on which

```math
B_{ij}/C_{ij}=P_i(x_j)/Q_i(x_j). \tag{5}
```

Cancel common polynomial factors, and choose the integral pair with joint coefficient gcd one. This still has polynomial height. For example encode a bounded-degree polynomial in one variable by using distinct powers of a sufficiently large fixed radix as the variable exponents, preserving all monomials before and after factorization. Each nonzero integral factor has polynomially bounded leading coefficient and roots by the elementary root bound on the product, hence polynomially bounded coefficients. Use Gauss's lemma and the bounded degree to conclude. On (5) both new values remain nonzero.
