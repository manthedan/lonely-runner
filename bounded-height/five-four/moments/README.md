# Two four-term configurations in powers of five

**Theorem.** Let $`n`$ be any power of five. Suppose $`E\subseteq\mathbb Z/(5n)`$ meets every unit class modulo five and contains more than $`2n+n/125`$ units. Then $`E`$ contains at least one of

```math
z+\{1,2,3,4\}h,\qquad z+\{-1,1,2,3\}h,
  \qquad 5\mid z,\quad 5\nmid h. \tag{1}
```

The class hypothesis is separate. In particular the count holds when $`|E|/(5n)>376/625=.6016`$. Together with [the four-unit certificates](../README.md), this gives the feasible law assigning mass $`1/4`$ to the multiples of five, uniform separately on them and the units.

The proof uses a finite computation with integer verification. All terminating decimals denote exact rationals. The [small-order argument](../order125.md) handles $`n=25`$ and also $`n=1,5`$ by taking full preimages at order 125. Suppose there is a least counterexample, so $`n=5L\ge125`$.

## 1. Projection and lifting

For $`i=1,2,3,4`$ write

```math
H_i=\{s\in\mathbb Z/n:i+5s\notin E\}.
```

The row labels $`s`$ above $`x\bmod L`$ form a slot with omission count

```math
D_i(x)=|H_i\cap(x+L\mathbb Z/n)|,\qquad m_i=\min_x D_i(x).
```

Use uniform $`x\bmod L`$. Put $`p_{it}=\Pr(D_i=t)`$ for $`m_i\le t\le5`$ and

```math
c_i=\mathbb E D_i=|H_i|/L,\qquad V_i=\mathbb E[D_i(1-D_i/5)].
```

Thus $`0\le m_i\le4`$ by assumption, and

```math
\sum_i c_i<10-.04,\qquad\sum_i m_i\le9. \tag{2}
```

Call an integer tuple $`v`$ with $`0\le v_i\le5`$ surviving if

```math
\prod_i (X+iY)^{v_i}\notin(X^5,Y^5)
  \quad\text{in }\mathbf F_5[X,Y].
```

If a projected occurrence of (1) modulo $`n`$ uses slots with counts $`v_i`$, the tuple cannot be surviving. Indeed lift its start and step by freely adding multiples of $`n`$. After rescaling the step variable by a unit, the four final digits vary by $`X+iY`$ on $`\mathbf F_5^2`$. The product of the linear factors excluding all omitted digits would vanish identically in the absence of a lift. A surviving top-degree term persists on reduction modulo $`X^5-X,Y^5-Y`$, contradicting that vanishing.

For a surviving tuple $`v`$ with $`v_i\ge m_i`$ keep, in each row, the projected slots with $`D_i\le v_i`$. The rows remain nonempty, and every componentwise smaller tuple also survives. Minimality therefore gives

```math
\sum_i \Pr(D_i\le v_i)\le 2+.008. \tag{3}
```

The five tuples $`(j,j,4-j,4-j)`$ for $`0\le j\le4`$ survive by expansion. If all $`m_i=0`$, summing (3) over these five gives $`20-\sum_i c_i\le10+.04`$, impossible. The computation tests the 113 remaining profiles $`m`$ up to multiplication of all physical entries by a unit, which permutes the first digits accordingly.

## 2. Common triples in three orientations

Use the six orientations below. Each column gives the offsets in row order in one instance of (1), with the first digit of the step specified.

```math
\begin{array}{c|rrrrrr}
  \text{index}&0&1&2&3&4&5\\\hline
  (d_1,d_2,d_3,d_4)&(1,2,3,4)&(1,2,3,-1)&(3,1,4,2)&(3,1,-1,2)&(2,-1,1,3)&(-1,3,2,1)\\
  h\bmod5&1&1&2&2&3&4
\end{array}
```

For a row $`j`$ let $`r_j=(2j,3j,4j)\bmod5`$ be the ordered list of the other three rows. In each orientation indexed by $`I_j`$ below, the entries on $`r_j`$ form an arithmetic progression.

```math
I_1=\{0,4,5\},\quad I_2=\{1,2,4\},\quad
I_3=\{2,3,5\},\quad I_4=\{0,1,3\}. \tag{4}
```

Any two entries in different rows prescribe a unique start and step for that orientation, as all differences of offsets are units. Thus each choice of the progression determines three alternatives for row $`j`$. After multiplying by a unit to make $`j=1`$, write the progression as $`P+d,P+2d,P+3d`$ where $`P\equiv d\equiv1\bmod5`$. By the displayed table the alternatives in row one are

```math
P,\qquad P+5d,\qquad P+5d/2. \tag{5}
```

The arithmetic works at either the projected or the original order.

Use uniform projected start and step in an orientation, subject to the indicated first digits. Each pair of projected slots in distinct rows is uniform and independent. The joint law on the three common slots is the same in all three orientations of $`I_j`$. In the order $`r_j`$ let $`T_j(v)`$ be the probability of the three counts $`v=(v_1,v_2,v_3)`$ in these slots.

For any triple of counts put

```math
f(v)=\min_{\substack{X,Y,Z\subseteq\mathbf F_5\\
(|X|,|Y|,|Z|)=(5-v_1,5-v_2,5-v_3)}}
|\{2x-y:x\in X,\ y\in Y,\ 2y-x\in Z\}|.
```

The checker evaluates this by enumeration. Fix a projected progression and lift it first without restrictions to a progression at the original order. In the three slots, write the available lifts relative to these representatives by adding $`n`$ times elements of $`X,Y,Z`$. Their progression condition is $`2y-x\in Z`$. The corresponding first alternative $`P`$ in (5) has final digit varying by $`2x-y`$. Hence at least $`f(v)`$ distinct labels in that slot are forced omissions. For every such label the two other alternatives are also omissions, shifted in the label coordinates by $`d,d/2`$ modulo $`n`$. These shifts are fixed by the projected progression.

## 3. Square bounds for forced omissions

Write $`F=f(v)`$ for $`v`$ sampled under $`T_j`$. For each of the functions and constants below we have

```math
b\,\mathbb E\phi(F)\le\big(\mathbb E\phi(D_j)\big)^2,\qquad
\begin{array}{ll}
  \phi(t)=(t-k)_+,& b=5-k,\quad 0\le k\le4,\\
  \phi(t)=\mathbf1_{t\ge k},& b=1,\quad 1\le k\le5.
\end{array} \tag{6}
```

To see this, again use $`j=1`$ by scaling. Write $`P=1+5p`$ so $`p\bmod L`$ and $`d\bmod n`$, $`d\equiv1\bmod5`$, parametrize the $`L^2`$ projected progressions. Look at the first and second alternatives in (5). For each ordered pair of slots $`s,s'`$ with $`s'-s\equiv1\bmod5`$, the conditions $`p\equiv s,\ p+d\equiv s'\bmod L`$ leave five values for $`d\bmod n`$. The upper bound on $`F`$ from the two slots is the intersection size of their omitted digits under the corresponding translation. All five translations occur once. For the first and third alternatives the identical calculation uses difference $`3\bmod5`$.

For two masks of sizes $`a,c`$ in $`\mathbf F_5`$ let $`r_u`$ be their intersection sizes over the five translations. In either line of (6),

```math
\sum_{u\bmod5}\phi(r_u)\le (5/b)\phi(a)\phi(c).
```

For indicators this is immediate. For positive parts it is immediate if $`k>\min(a,c)`$. Otherwise it follows from the ordinary prime-order Pollard bound
$`\sum_u\min(k,r_u)\ge k\min(5,a+c-k)`$ for $`k\le\min(a,c)`$, also checked directly in the script. Indeed the excess sum is at most $`(a-k)(c-k)+k(a+c-5-k)_+`$, and $`(a-k)(c-k)\ge(5-k)(a+c-5-k)`$ by $`(5-a)(5-c)\ge0`$.

Let $`A_t`$ be the sum of $`\phi(D_1(s))`$ for $`s\equiv t\bmod5`$. Taking the better of the two differences gives

```math
L^2\mathbb E\phi(F)\le\frac5b
\min\left(\sum_t A_t A_{t+1},\sum_t A_t A_{t+3}\right)
  \le\frac{(\sum_t A_t)^2}{b},
```

where the two sums together count every unordered pair of distinct classes once. This proves (6).

## 4. A spectral inequality at an anchor

Fix $`j`$ and one of the other rows $`h`$ as an anchor. In this section $`h`$ denotes the row number. Prescribe the physical anchor $`h+5q`$ and consider the three alternatives on row $`j`$ for a progression through that anchor. They are related by dilations about the anchor. For example in (5), if the anchor is $`P+rd`$, $`r\in\{1,2,3\}`$, their differences from it are proportional to

```math
-r,\quad 5-r,\quad 5/2-r.
```

Up to common factors and reordering these triples are $`(1,-4,6)`$ for $`r=2,3`$, and $`(1,-4,-3/2)`$ for $`r=1`$. Thus if $`\mathcal L`$ is the list of six ordered ratios of distinct multipliers in the corresponding triple, the relations on row labels are

```math
T_{\lambda,q}(s)=\lambda s+(1-\lambda)q+u_\lambda(h-j),
  \qquad u_\lambda=(1-\lambda)/5,\quad
\lambda\in\mathcal L.
```

Both $`\lambda`$ and $`u_\lambda`$ are units, using rational arithmetic with denominators prime to five. In particular these permutations depend only on $`q\bmod L`$.

For a nonempty set $`Q`$ of projected anchor slots put $`y=|Q|/L`$. Let $`g=g(y)`$ be the smallest nonnegative number satisfying

```math
\begin{aligned}
  g&\ge y-.03,\\
  1000yg&\ge ay-b,\quad (a,b)\in\mathcal B,\\
  \mathcal B&=\{(550,22),(750,61),(1200,276),(1500,531),
    (800,76),(2000,1000)\}.
\end{aligned} \tag{7}
```

**Gap lemma.** Average over $`q\in Q`$ and $`\lambda\in\mathcal L`$. Then

```math
\mathbb E_{q,\lambda}
|H_j\setminus T_{\lambda,q}^{-1}H_j|
  \ge g L V_j. \tag{8}
```

We prove the lemma in Section 5. First we explain the inequalities used from it.

For a fixed projected anchor $`q`$, varying one other common projected entry gives $`L`$ equally likely projected progressions. Each of the $`f(v)`$ forced labels in Section 2 lies in the simultaneous intersection of the three omission sets when aligned by the dilations. Any one of the three alternatives can serve as first label, since the others vary bijectively with it. Distinct progressions through $`q`$ have distinct projected first labels. In particular the sum of $`f(v)`$ over those $`L`$ progressions is at most $`|H_j\cap T_{\lambda,q}^{-1}H_j|`$ for every ordered ratio. Average over $`q,\lambda`$ and divide by $`L`$. Consequently

```math
\mathbb E[F\mid q\in Q]\le c_j-g V_j. \tag{9}
```

Here the condition refers to the projected anchor in the common triple, without requiring a particular lift of it. For each actual forced label the anchor lift realizing it may be different, but $`T_{\lambda,q}`$ is the same for every lift.

Three uses of (9) and (8) enter the verification.

* For $`Q=\{q:D_h(q)<5\}`$ take one available lift of the anchor in each slot. Among the $`n`$ progressions through that lift, the other two common rows each vary bijectively. Unless one of their entries is an omission, all three alternatives on row $`j`$ must be omissions. Writing $`e_h=\sum_{i\ne h}c_i-5`$, each pairwise loss is therefore at most $`e_h L`$. In particular $`e_h\ge0`$, and

```math
1000y e_h\ge (ay-b)V_j
  \quad ((a,b)\in\mathcal B). \tag{10}
```

* For the minimum slots $`D_h=m_h`$ we use their nonempty conditional distribution. In (9) we take $`g\ge p_{h,m_h}-.03`$. For any two chosen rows $`j,k`$ different from $`h`$ there is an orientation in $`I_j\cap I_k`$. Its conditional law on the four counts has the original single-row marginals on the other three rows, by pairwise independence, and supports both estimates (9) simultaneously.
* For $`Q=\{q:D_h(q)\le u\}`$, $`m_h\le u<5`$, multiply (9) by $`1000y`$ and apply the first four pairs in $`\mathcal B`$, giving

```math
1000\mathbb E[F\mathbf1_{D_h\le u}]
  \le1000yc_j-(ay-b)V_j. \tag{11}
```

The expectation on the left uses $`T_j`$.

## 5. Proof of the gap lemma

Use counting measure on $`\mathbb Z/n`$. Each loss in (8) is half the squared distance of $`1_{H_j}`$ from its composition with $`T_{\lambda,q}`$. Keep only characters of order $`n`$. These form an invariant subspace, and the squared norm of the projection of $`1_{H_j}`$ is $`L V_j`$, by subtracting its mean on each slot. It suffices to bound the largest eigenvalue of the average composition on this subspace by $`1-g`$. This average is self-adjoint since the list is invariant under inversion.

Put $`M=L/5`$ and define

```math
w(b)=\left|\frac1{|Q|}\sum_{q\in Q}
\exp(2\pi\mathrm i bq/L)\right|.
```

On each of the four nonzero residue classes $`a\bmod5`$ in $`\mathbb Z/L`$, define

```math
(Pf)(m)=\tfrac16\sum_{\lambda\in\mathcal L}
w(u_\lambda m)f(\lambda m).
```

This matrix is symmetric since $`\lambda u_{\lambda^{-1}}=-u_\lambda`$. Its norm bounds the averaged composition on the corresponding frequencies. Indeed composing a normalized character of frequency $`m`$ with $`T_{\lambda,q}`$ gives frequency $`\lambda m`$ with a phase. The average phase has modulus $`w(u_\lambda m)`$. Bound the inner product by taking absolute values, then group frequencies modulo $`L`$ and apply Cauchy–Schwarz on the five lifts of each. The bound is the quadratic form of $`P`$ on the vector of Euclidean norms of those groups.

Write $`\rho`$ for the largest of these four norms. The largest eigenvalue of the original averaged composition on the retained subspace is at most $`\rho`$, and $`\rho\le1`$ by the row sums. Thus it suffices that $`1-\rho`$ satisfy (7), except where we bound the composition directly. Also $`\rho\le(1-y)/y`$ by summing the characters over the complement, giving the line $`(2000,1000)`$.

### Trace bounds

For nonzero $`a\bmod5`$, orthogonality gives

```math
B_a=\sum_{b\equiv a\bmod5}w(b)^2
  =\frac{M}{|Q|^2}\sum_{s\bmod M}
  \left|\sum_{t:\ s+tM\in Q}\exp(2\pi\mathrm i at/5)\right|^2,
```

where $`b`$ runs modulo $`L`$ and $`0\le t<5`$. In one cell of cardinality $`u`$, the squared modulus is at most $`1.31u`$. Its combination with the squared modulus at $`2a`$, with coefficients four and two, is at most $`6u`$. With coefficients eight and two the bound is $`10.86u`$. The [spectral checker](spectral.py) tests all 32 masks. Thus

```math
B_a\le .262/y,\qquad 4B_a+2B_{2a}\le6/(5y),\qquad
8B_a+2B_{2a}\le10.86/(5y).
```

For the trace of $`P^2`$ count pairs of multipliers with product one modulo $`L`$. Bound each product of weights by the mean of their squares. Summing over the initial frequency gives $`B_{u_\lambda a}`$ for the term with multiplier $`\lambda`$, since the previous multipliers permute the class. For $`L\ge125`$ the six multipliers are distinct modulo 125 and come in inverse pairs. Four have $`u_\lambda`$ of one absolute residue class modulo five and two of the other. Thus $`\rho^2\le 6/(5y\cdot36)=1/(30y)`$. For $`L=25`$ there are two pairs of coinciding multipliers. The residues are $`6,21`$ twice and $`11,16`$ once, or vice versa. Thus in all cases

```math
\rho^2\le .0604/y,\qquad
\rho^2\le .0604(1-y)/y^2.
```

The second inequality uses the same calculation on the complement. Bounding the square roots by their tangents gives the four lines $`(750,61),(800,76),(1200,276),(1500,531)`$ in (7). In detail use $`\sqrt{.0604t}\le ut+.0604/(4u)`$ with $`t=y`$ and $`u=.25,.20`$, then $`t=1-y`$ and $`u=.20,.50`$.

For $`L\ge125`$, $`y\rho\le\sqrt{y/30}\le .45y+.022`$, proving the remaining line. For $`L=25`$ the estimate $`\sqrt{.0604y}\le .45y+.022`$ works for $`y\ge.2`$ by squaring.

### Small sets of anchors

At $`L=25`$ write $`k=25y`$. For $`k=1`$ the line $`(550,22)`$ follows from $`g\ge0`$. For $`2\le k\le4`$ the [spectral checker](spectral.py) bounds $`\rho\le.45+.55/k`$, as required. Translate $`Q`$ to contain zero and enumerate the rest. In each five-row block replace the weights by rational upper bounds, obtaining $`\widetilde P`$. The check is

```math
\max_i (\widetilde P^{16}\mathbf1)_i
  \le(.45+.55/k)^{16}.
```

This bounds the norm of the symmetric matrix $`P`$ by taking the maximum row sum of $`P^{16}`$. The weights come from square roots rounded up after bounding $`\cos(2\pi j/25)`$ by the degree-twelve Taylor polynomial evaluated at $`2(3.14159)j/25`$, first reducing $`j`$ up to sign to the range $`0\le j\le12`$. This uses monotonicity on $`[0,\pi]`$ and the alternating remainder. The same rational cosine bounds handle the 32 masks above.

It remains to justify $`g\ge y-.03`$. For $`.06\le y\le.5`$ use the line $`(550,22)`$, for $`.5\le y\le.85`$ use $`(1200,276)`$, and for $`.85\le y\le1`$ use $`(2000,1000)`$. Each comparison reduces to a concave quadratic nonnegative at both endpoints. For $`y\le.03`$ use $`g\ge0`$.

If $`.03<y<.06`$ and $`L\ge125`$, use the trace of $`P^4`$. At most 122 of the $`6^4`$ words in the multipliers have product one modulo 125, necessary for return. Bound the product of four weights by the average of their fourth powers, each at most its square. As for the second moment, this gives

```math
\rho^4\le\frac{122}{6^4}\frac{.262}{y}<.97^4
```

and suffices. At $`L=25`$ this last range has $`k=1`$ and $`y=.04`$. Bound the original composition directly. All six multipliers modulo 625 are powers of six, and $`T_{6,q}`$ acts as a single cycle on $`\mathbb Z/125`$. Indeed on the physical differences it multiplies by six, of order 125 modulo 625 by the valuation of $`6^{5^j}-1`$, equal to $`j+1`$ by the binomial theorem. For each nonconstant cycle frequency $`t`$ the eigenvalue is the mean of
$`\cos(2\pi t d/125)`$ over the exponents $`d`$ of the six multipliers. The script checks it is less than $`.99`$ by the same Taylor bound. This completes (7) and (8).

## 6. The finite moment calculation

We now treat (2), (3), (6), (9)–(11) as restrictions on probabilities. The [checker](moments.py) works in integer arithmetic. A row index in the code is one less than in the paper. For each remaining profile, form a list of variables in $`[0,1]`$.

1. Use all $`p_{it}`$ and all unordered products $`p_{it}p_{ju}`$, including squares and products within one row. Normalize the row sums to one and include those equalities multiplied by each $`p_{ju}`$. Use (2) with weak inequality and (3) for maximal surviving thresholds above $`m`$, both alone and multiplied by each $`p_{ju}`$. Include $`e_h\ge0`$ and (10). These expressions are linear in the variables just specified.
2. For the conditional use of (9), take one joint distribution on nonsurviving count tuples for each choice of an anchor and a pair of other rows. Restrict the anchor count to its minimum. Fix the marginal distributions on the other three rows and impose (9) for the chosen pair with $`g\ge p_{h,m_h}-.03`$.
3. Use the four triple distributions $`T_j`$. Impose (6) and (11) with the products from step 1. To enforce their marginals, take the two orientations in $`I_1\cap I_2`$ and $`I_3\cap I_4`$, one from each intersection. For each take a joint distribution supported on nonsurviving count tuples, requiring the pair marginals to equal the corresponding products and the two common triple marginals to equal the indicated $`T_j`$.

These are necessary conditions. In particular any actual counterexample supplies values satisfying them, with the products having their true meanings.

The [certificate](proof.json.gz) uses two further operations on the marginal variables. It may add the expansion of any square

```math
(16t\cdot p-e)^2\ge0
```

for an integer vector $`t`$ and integer $`e`$. It may split an interval containing $`x=\Pr(D_i\le j)`$ at its midpoint, starting from $`[0,1]`$. In a child interval $`[a,b]`$ add $`a p_{ku}\le x p_{ku}\le b p_{ku}`$ for each marginal, and $`(x-a)(x-b)\le0`$. Products in these rows again refer to step 1.

Each leaf gives integer multipliers of the rows, nonpositive on upper bounds and unrestricted on equalities. Let the combination be $`\sum_i c_i' z_i\ge b'`$, where $`z_i`$ are the variables. The checker verifies $`b'>\sum_i\max(0,c_i')`$. This contradicts $`0\le z_i\le1`$. The two children of every split exhaust the parent interval, so the calculation excludes all remaining profiles and proves the theorem.

### Replay

Run the [order-125 check](../order125.md) first. In this directory run with Python 3.10 or later.

    python3 -IB spectral.py
    python3 -IB moments.py

Expected output

    Verified 32 column masks and 18592 matrix bounds
    Verified 113 profiles and 369 integer inequalities
