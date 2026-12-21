# Sampling a measurable set with few rational assignments

[Main theorem](README.md) · [Application](deletion.md)

Use the [continuous assignment ratio](README.md#2-large-fourier-values). The corresponding ratio for a finite set of rows $`\mathcal T`$ is

```math
\sup_{\mathcal F}
  \frac{\#(\mathcal T\cap\mathcal C(\mathcal F))}
{K+\sum_{(q,U)\in\mathcal F}qU}.
```

**Lemma 3.** Let $`K,X`$ be polynomial in $`N`$ with $`K\ge N^\gamma`$ for some fixed $`\gamma>0`$. If a measurable set $`S`$ of angles has measure $`\gtrsim K/X`$ and

```math
\mathcal A(S;X,K)\lesssim N^{-d}
```

for a fixed $`d>0`$, then there are $`\asymp_* K`$ rows in $`S`$ with spacing $`\gtrsim1/X`$ and row ratio $`\lesssim N^{-a}`$ for some fixed $`a>0`$.

**Proof.** Fix $`0<a<\min(d,\gamma)/10`$. Draw $`\lceil K\rceil`$ independent uniform samples from $`S`$. Any one interval of a partition into $`\lceil X\rceil`$ equal cells has expected count $`\lesssim1`$. Thus with probability tending to one all the cell counts are subpower. Indeed for a binomial count with mean $`\mu`$, the probability it reaches an integer $`B`$ is at most

```math
(\mathrm e\mu/B)^B
```

by a union bound over subsets of the trials. Use a common $`B`$ larger than $`(1+\max\mu)(1+\log N)^2`$ by at most one.

For the row ratio, families of cost exceeding $`K N^a`$ satisfy the desired bound immediately. In any other family merge equal denominators and round each $`U`$ up to a dyadic power, enlarging the union and increasing the cost by at most a factor two. There are $`O(\sqrt{K N^a})`$ distinct denominators since $`U\ge1`$ and the sum of the first $`j`$ positive integers is at least $`j^2/2`$. Each pair in such a family has polynomially many possible choices. Thus the number of rounded families is at most

```math
\exp\big(O(\sqrt{K N^a}\log N)\big).
```

For each, the expected number of samples covered by its union is $`\lesssim K N^{a-d}`$. The binomial bound at $`\lceil K N^{-a}\rceil`$ makes the probability of reaching this count at most $`\exp(-K N^{-a})`$ eventually. The union bound over all families tends to zero since $`K\ge N^\gamma`$ and $`3a<\gamma`$. This proves the row ratio bound for the multiset of samples.

Take a realization with both properties. Keep one point per occupied cell and then a subset of at least one third the resulting size in mutually nonadjacent cells, allowing for adjacency across zero. This gives the required spacing and cardinality. The row ratio cannot increase on restriction. This proof needs no assumption that $`S`$ occupies a large fraction of any single cell.
