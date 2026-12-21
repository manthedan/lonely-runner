# Independent choices of row coordinates

[Preparing the graph](graph.md) · [Free coordinates](projection.md) · [A common hyperplane](forms.md)

Use the pruned graph with parameters $`M,B,C,D`$ from [the degree calculation](graph.md#1-degrees-and-spans). Identify each $`W_L`$ with $`\mathbb R^h`$ by any fixed linear isomorphism for that row.

## 1. The selection

For distinct rows $`L_1,\ldots,L_j`$, a record is a column $`T`$ different from them and a list $`y_1,\ldots,y_j`$ with each $`y_i`$ shared by $`L_i,T`$ in the graph. We allow repetitions among these labels. At a fixed $`T`$ there are at most $`\lesssim C^j`$ records by (1).

**Lemma 3.** For any fixed $`r`$, on a subsequence we can choose $`r`$ distinct rows giving $`\gtrsim M C^r`$ records, among which no nonzero multilinear form on $`W_{L_1}\times\cdots\times W_{L_r}`$ vanishes throughout.


In fact after $`j`$ choices we keep $`\asymp_* M C^j`$ records on which any such form has at most $`M C^j P^{-\eta_j}`$ zeros for some fixed $`\eta_j>0`$. Here multilinear means linear in each argument separately. For $`j=1`$ every row works. Each of its $`\asymp_* B`$ labels yields $`\asymp_* D`$ other rows as columns. A nonzero linear form vanishes on at most $`B P^{-\delta}`$ of its labels by (3), giving the assertion since $`DB=MC`$.

## 2. Appending a row

Suppose the assertion holds at $`j<r`$. For fixed values of the $`j`$ labels the column has at most $`\lesssim D`$ choices by its first label. Thus apply [Lemma 2](projection.md#1-statement) with $`u=J+j\kappa`$, $`s=jh`$ and all nonzero multilinear forms. Choose

```math
0<\rho<\min\{\lambda,(J-\tau)/(2a)\}
```

in its [open cell construction](projection.md#4-open-cells). Use the $`\asymp_*MC^j`$ records retained there, omitting the boundary.

Consider all extensions by a new row $`L`$ and a shared label $`y`$ at $`L,T`$. There are

```math
\asymp_* M^2 C^{j+1} \tag{6}
```

extensions. Indeed each record yields $`\asymp_*BD`$ choices using the cliques of $`T`$ and omitting the bounded list of forbidden rows. Each new row contributes at most $`\lesssim MC^{j+1}`$ extensions by (1). Hence $`\gtrsim M`$ rows each contribute $`\gtrsim MC^{j+1}`$, taking the cutoff at half the average.


For each new row choose a nonzero multilinear form $`F_L`$ in all $`j+1`$ slots vanishing on as many extensions in that row as possible. At fixed $`L`$ the values of $`y`$ making the form identically zero in the first $`j`$ slots are in a proper subspace. These choices together cost at most

```math
\lesssim M(B P^{-\delta})D C^j
  = M^2 C^{j+1}P^{-\delta}
```

extensions, using the number of columns sharing the last label and the multiplicity at each column.

For every other pair $`L,y`$ separate its vanishing extensions according to the open cell of the projected first $`j`$ labels. By (5) the number of groups is $`\lesssim MB R^{a-1}`$. For the group sizes $`m_g`$ we have

```math
\sum_g m_g^2
  \lesssim (MC^j)^2 DC/R^a+ M^2 C^{2j+1}
  \lesssim (MC^j)^2 DC/R^a.
```

Indeed for distinct columns the ordered pair of old records has $`\lesssim (MC^j)^2/R^a`$ possibilities by the cell size. The columns have at most $`\lesssim C`$ shared labels, each allowing $`\lesssim D`$ new rows. For equal columns use $`\lesssim M C^{2j}`$ pairs of records and $`\lesssim BD=MC`$ extensions. The choice of $`\rho`$ ensures $`R^a\le D`$.

Thus Cauchy–Schwarz gives

```math
\sum_g m_g\lesssim M^2 C^{j+1} R^{-1/2}.
```

Together with the identically zero cases this saves a fixed power over (6). Some row of large contribution therefore has at most $`MC^{j+1}P^{-\eta_{j+1}}`$ vanishing extensions for fixed $`\eta_{j+1}>0`$. By maximality this works for every nonzero multilinear form. Keep all extensions at this row to complete the induction.


## 3. A common space

Take $`r\ge h+1`$. The chosen spaces $`W_{L_i}`$ must all coincide. Indeed all labels of each record lie in $`W_T`$ of dimension $`h`$. Thus every alternating minor on any $`h+1`$ slots vanishes. If the chosen spaces were different, order $`h+1`$ slots with the first and last different. Take a first vector outside the last space, then extend to $`h`$ independent vectors one slot at a time, possible by dimension. Their span differs from the last space, so a last vector extends them to $`h+1`$ independent vectors. One minor is a nonzero multilinear form on these slots. Multiplying by any nonzero linear form in each unused slot contradicts Lemma 3.

Call the common space $`W`$. Two of the selected rows cannot have equal trace on $`\Lambda_W`$, since then all $`\gtrsim B`$ chosen labels in the first would be in both full rows, contradicting the bound $`\lesssim C`$ in (1). In particular the common index type in [§2 of the preparation](graph.md#2-scales-before-choosing-the-rows) must be prime.

For **every** column $`T`$ giving a record, $`T\cap\Lambda_W`$ also has prime index and is distinct from all the selected traces. Indeed it cannot contain even one of those traces by the same intersection bound. We do not need $`W_T=W`$.
