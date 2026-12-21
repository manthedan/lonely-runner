# Expressing variables by a few starting variables

[Results](README.md) · [Determinants](minors.md)

## 1. A fixed slope

First seek one certificate per record outside weight $`N^{2-\epsilon}`$, with some $`\epsilon>0`$ and a fixed size bound. If this fails, take a sequence on which the size limit tends to infinity and records having no such certificate have weight $`N^{2-o(1)}`$. Use successive limits $`j`$ and savings $`1/j`$, choosing $`N`$ arbitrarily large for each. Keep just these records. By choosing a common role having $`f_i\ge N^\sigma`$ we can still keep weight $`N^{2-o(1)}`$. Write the equation with this role first as

```math
a x+b y+c z=0,\qquad f_x=|a|G/(y,z)\ge N^\sigma.
```

Subscripts $`x,y,z`$ include the roles. Denote the variables by $`Y_x,Y_y,Y_z`$.

At fixed $`y,z`$ and fixed slope $`b/c=b_0/c_0`$ in lowest terms, the total weight is at most

```math
N^{-\sigma+o(1)}. \tag{4}
```

Indeed write $`b=m b_0,\ c=m c_0`$ with a signed integer $`m`$. Put $`g=(y,z)`$. Divide by $`g`$ to see that $`f_x`$ divides $`m(b_0 y/g+c_0 z/g)`$. Since $`\gcd(m,a)=1`$, it divides the expression in parentheses. This is a fixed nonzero integer of magnitude at most $`2N^{2B}`$. Each of its $`N^{o(1)}`$ possible divisors at least $`N^\sigma`$ costs at most $`N^{-\sigma}`$ by (2).

## 2. Growth

For some $`\rho=N^{-o(1)}`$ discard vertices in any position of current incident weight below $`\rho N`$, iterating until all remaining degrees meet the threshold. A vertex is a label in a specified role. There are at most $`3CN`$ vertices, so taking $`\rho`$ to be the initial weight divided by $`6CN^2`$ retains at least half the weight.

Use the [growth argument for small relations](../short-span/paths.md#9-from-the-captured-centers-to-positive-mass) with the saving (4). Call a variable expressed if we have written it as a linear combination of the starting variables using some of the equations from surviving records. At any time we may designate a new starting variable. Begin with a single $`Y_x`$ as such a variable.

Suppose we have expressed a set $`A`$ of variables in the first role. We identify it with the corresponding set of labels. Stop if we have at least $`\rho N/2`$ expressed variables in any one role. Otherwise consider all records through $`A`$. Call $`z`$ special if for some fixed $`y`$ there are two such records at $`y,z`$ with different slopes $`b/c`$. Then $`Y_z`$ can be expressed by solving the two equations for $`Y_y,Y_z`$. If at least $`\rho N/2`$ such $`z`$ occur, do this for them and stop.

Otherwise ignore records with special $`z`$ for this round only. This loses at most $`|A|\rho N/2`$ weight by (2) at pairs $`x,z`$. Therefore some fixed $`z`$ retains weight at least $`\rho |A|/(2C)`$. By (4) it reaches at least $`|A| N^{\sigma-o(1)}`$ different $`y`$. Add $`Y_z`$ as a starting variable if necessary, and express those $`Y_y`$ by one equation each.

For any set of $`m`$ expressed variables in one role we may reach at least $`m\rho/C`$ in any other role. Use all surviving records, fix a label in the third role by averaging and use (2) at the new pair to count distinct labels. Add at most one starting variable. Apply this to return from the second role to the first. The resulting first set is larger by at least $`N^{\sigma/2}`$ for large $`N`$, so we stop after a bounded number of rounds.

The procedure uses a bounded number $`r`$ of starting variables. Each expression is a consequence of at most a bounded number of equations. Its coefficients are rational of height at most $`N^{O(1)}`$. Indeed the depth is bounded and each new expression uses a bounded number of rational operations on earlier entries and on integers of size at most $`N^B`$. In a simultaneous solution use a two by two determinant that is nonzero by the slope test.

## 3. A large family using the expressions

From $`\rho N/2`$ or more expressed variables in one role the incident weight is at least $`\rho^2 N^2/2`$. Permute roles temporarily to call this the first role. Write $`D_y`$ for the full weight at a second label $`y`$ from the expressed first set. For each third label $`z`$ we can add its variable and reach all $`y`$ occurring with it and an expressed first variable. A given $`y`$ occurs with at least $`D_y`$ different $`z`$ by (2). Some $`z`$ therefore reaches a set $`B`$ with

```math
\sum_{y\in B} D_y\ge (CN)^{-1}\sum_y D_y^2
  \ge \frac{\rho^4 N^2}{4C^2}.
```

Add this one variable, keeping any earlier expressions, and express those in $`B`$. Every third variable contributing to the sum on the left can now be expressed with just one more equation. If a pivot already has an expression we may introduce its variable afresh as a starting variable. All expressions used remain valid on solutions of their defining equations. Fix one expression for each of the resulting variables, including the starting ones. We have obtained a family $`\mathcal E`$ of weight $`N^{2-o(1)}`$ on expressed variables, with the same type of bounds on number, cost and height. Roles here may have been permuted at stopping. Restore the order of §1 for the rest of the proof.
