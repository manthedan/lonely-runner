# A determinant for fractions with moving moduli

[Main results and proof index](README.md)

Use [the graph from the six terms](transition.md#3-encoding-the-six-terms). The aim is to write $`U(x,d)`$, on $`\gtrsim H^6`$ edges, as the ratio of two linear forms depending on $`d`$ evaluated on a vector of fixed dimension depending on $`x`$. The construction adapts [the determinant in Inverse Sections](../inverse-sections/chart.md) to rational entries in a narrow range of degrees.

## 1. The minor

Use the fixed $`\delta>0`$ of Lemma 2. Take a sufficiently small fixed $`0<\gamma<1/10`$ and a sufficiently large fixed integer $`k`$. Use

```math
h=\lfloor (1/2-\gamma)k\rfloor,\qquad j=\lceil (1/2+\gamma)k\rceil,\qquad
\mathcal S=\{S\subseteq[1,k]:h\le |S|\le j\},\quad
m=|\mathcal S|,\qquad l=m-2^{k-1}.
```

Then $`m/2^k\to1`$ as $`k\to\infty`$ by the variance of a binomial variable. Thus, choosing $`7\gamma<\delta/2`$, we may fix $`k`$ with $`l>0`$ and

```math
(2k+3j-4h)m<(3+\delta) k l. \tag{4}
```

For $`k`$ different moduli $`d_i`$ consider rows $`x`$ incident with all of them. On each row write

```math
x=X/Y,\qquad U_i=U(x,d_i)=A_i/B_i.
```

For the columns $`S\in\mathcal S`$ use the integer entries

```math
X^{j-|S|} Y^{|S|-h}
\prod_{i\in S} A_i \prod_{i\notin S} B_i.
```

These have absolute value $`\lesssim H^{2k+3j-4h}`$ by the bounds following (3). They are the entries $`\prod_{i\in S}(U_i/x)`$ times the common nonzero row factor $`X^j\prod_i B_i/Y^h`$.

Consider any order-$`m`$ minor $`\Delta`$. We show that if nonzero then $`|\Delta|\gtrsim H^{(3+\delta)kl}`$, contradicting the entry bound and (4).

Indeed let

```math
C_i=(A_iY-XB_i)/d_i,
```

integral by (3). Multiply each row by $`Y^h`$ and expand $`A_i Y=X B_i+d_i C_i`$ in its columns. Each column $`S`$ becomes a sum over $`T\subseteq S`$ of the integer column with entries

```math
X^{j-|T|}\prod_{i\in T} C_i\prod_{i\notin T} B_i
```

times $`\prod_{i\in T} d_i`$. Thus in the determinant expansion all chosen $`T`$ must be different for a nonzero contribution. Every $`i`$ must occur at least $`l`$ times since at most $`2^{k-1}`$ of these subsets omit it. Consequently $`\prod_i d_i^l`$ divides $`\Delta\prod_x Y^h`$, with the product over the minor's rows. Each $`Y`$ is coprime to all $`d_i`$ here, so that product of powers of the moduli divides $`\Delta`$ itself. This proves the asserted lower bound without any pairwise coprimality condition on the moduli.

The columns are therefore linearly dependent. Dividing out the common row factors gives a nonzero polynomial of degree at most one in each variable which vanishes on

```math
(U_i/x)_{i=1}^k
```

for all common rows of this ordered tuple of moduli.

## 2. The rational description

For $`1\le t\le k`$ consider tuples of a row $`x`$ and $`t`$ distinct moduli joined to it. A family of such tuples is dense if there are $`\gtrsim H^{4+2t}`$. The sum of $`k`$th powers of row degrees and the negligible cost of repeated entries show density for the tuples of §1.

On a subsequence choose the least $`t`$ allowing a dense family with a relation as above. Each ordered tuple of moduli has its own nonzero polynomial of degree at most one in each coordinate, vanishing on the rows of the family at those moduli. Write a polynomial as

```math
P(V_1,\ldots,V_{t-1})+V_t Q(V_1,\ldots,V_{t-1}),
  \qquad V_i=U_i/x.
```

The value of $`Q`$ is nonzero on a dense subfamily. Otherwise one dense case either has $`Q`$ identically zero and $`P`$ nonzero vanishing on the rows, or has $`Q`$ a nonzero polynomial vanishing on them. For each shortened tuple choose the omitted modulus giving the most rows of this case. Losing a factor at most $`\lesssim H^2`$ gives a dense family with a relation at $`t-1`$, impossible by minimality or since a nonzero constant cannot vanish.

Fix the first $`t-1`$ moduli keeping $`\gtrsim H^6`$ edges with $`Q\ne0`$, and write $`d`$ for the last modulus. There $`U(x,d)=-xP/Q`$. Take a row vector $`v_x`$ consisting of the squarefree monomials in $`V_1,\ldots,V_{t-1}`$ and their products with $`x`$. This gives linear forms $`P_d,Q_d`$ in a fixed dimension with

```math
U(x,d)=P_d(v_x)/Q_d(v_x),\qquad Q_d(v_x)\ne0. \tag{5}
```

Only the retained edges are required to obey (5).
