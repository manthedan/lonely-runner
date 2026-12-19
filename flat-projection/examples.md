# Obstructions at every smaller fixed logarithmic exponent

[Main results and proof index](README.md)

We extend the [one-replacement example](../center-frequency/projection-example.md) by allowing a fixed number $`m\ge1`$ of replacements. The resulting lists have

```math
\log b_v\asymp_m(\log N)^{m/(m+1)}
```

uniformly and an absolute discrepancy bounded below in terms of $`m`$. We may use a squarefree $`Q`$ whose least prime tends to infinity, with every defect prime, and with the speeds between one common scale and twice that scale. In particular the conclusion of the [flat projection theorem](README.md#1-the-flat-projection-theorem) can fail under $`b_v\ge\exp((\log N)^\alpha)`$ for any fixed $`\alpha<1`$.

## 1. Choosing the bands

Take an integer $`h\to\infty`$, put $`U=2^h`$, $`K=\lfloor h^{1/m}/2\rfloor`$ and $`s=m+3`$. Use $`h`$ prime bands

```math
\mathcal P_i=\{p:2^{h+s i}\le p<2^{h+s i+1}\},
  \qquad 0\le i<h.
```

Write $`\mathcal P`$ for their union. Each band has reciprocal-prime mass between two positive constants depending on $`m`$ times $`1/h`$, by the prime number theorem. Form all $`c`$ obtained by picking one prime from each of $`K`$ distinct bands. Denote their total reciprocal sum by $`S`$. Then

```math
\exp(-O_m(K\log h))\le S
  \le O_m(1)^K/K!=o(1). \tag{11}
```

The lower bound follows even from one fixed choice of the $`K`$ bands.

For such a $`c`$ call its set of band indices $`I`$. We want $`I`$ to have at least $`c_m h`$ distinct sums of $`m`$ distinct members, with $`c_m>0`$. We show this holds on at least half the mass $`S`$.

Under reciprocal weighting the law of $`I`$ assigns weight proportional to the product of the individual band masses. For any fixed $`a\le2m`$, the probability of containing $`a`$ specified indices is $`O_m((K/h)^a)`$. Indeed, exchange the $`a`$ indices for an arbitrary $`a`$-subset of the complement. The two product weights differ by at most a fixed factor. There are $`\binom{h-K}{a}`$ choices out and at most $`\binom K a`$ inverses. Count the ordered pairs of $`m`$-subsets having equal sum. There are $`\binom K m\asymp_m h`$ identical pairs. For distinct subsets with union size $`a`$, there are $`O_m(h^{a-1})`$ choices among all $`h`$ indices, since some index is determined by the others. Thus the expected total count is

```math
O_m\!\left(h+\sum_{a=m+1}^{2m}K^a/h\right)=O_m(h).
```

Markov's inequality and Cauchy applied to the representation counts of the sums prove the assertion.

Put $`J_0=m(s+2)`$. Split the $`c`$'s into bins $`[U^j,U^{j+1})`$. There are $`O_m(K)`$ bins meeting the support. Choose a bin whose mass $`W`$ of $`c`$'s satisfying the sum condition has

```math
W\gg_m S/K,\qquad
\sum_{U^{j-J_0}\le c<U^{j+1+J_0}}\frac1c
  \le 4(2J_0+1)W. \tag{12}
```

Indeed the total good mass in bins failing the second condition is at most $`S/4`$ by summing the enlarged masses. Call the good $`c`$'s in this bin central, and take $`\mathcal C`$ to consist of all $`c`$ in the enlarged interval.

## 2. The speeds

Put $`D=U^{j+2J_0+s+6}`$, and use all primes

```math
\mathcal B_c=\{b:D/c\le b<2D/c\}
  \quad(c\in\mathcal C).
```

These primes exceed every prime of $`\mathcal P`$. Their logs are comparable to $`h`$ in terms of $`m`$. By the prime number theorem their count for each $`c`$ is comparable to $`D/(ch)`$, and their reciprocal sum comparable to $`1/h`$.

Let $`M`$ be the product of the primes in $`\mathcal P`$ and $`Q`$ the product of all distinct primes in the union of the $`\mathcal B_c`$. Use

```math
v=MQ/(cb),\qquad c\in\mathcal C,\quad
b\in\mathcal B_c.
```

These speeds are distinct with defect $`b`$, and all lie in $`(MQ/(2D),MQ/D]`$. By (12) the number $`n`$ satisfies $`n\asymp_m DW/h`$. Since $`j\asymp_m K`$ and (11) holds, $`\log n\asymp_m K h`$. We take $`N=A n`$ with a sufficiently large fixed integer $`A`$ depending on $`m`$, giving the claimed defect sizes and $`n\gg_m N`$.

## 3. Many lifts

For $`x`$ uniform modulo $`M`$, call $`x`$ good when the primes of $`\mathcal P`$ dividing it are exactly those of a central $`c`$ and $`m`$ additional primes from distinct unused bands. For a fixed central $`c`$ the chance of this configuration with that witness is $`\gg_m1/c`$. Indeed the required factors divide with probability $`1/c`$, and the probability of excluding all other primes is bounded below before allowing the $`m`$ additions. The sum of the products of reciprocal masses over all $`m`$ distinct fresh bands is bounded below since $`h-K\ge h/2`$. At most $`\binom{K+m}m=O_m(h)`$ witnesses give the same $`x`$. Thus the number of good $`x`$ is $`\gg_m MW/h`$.

For a good $`x`$, insert the $`m`$ extra primes into a central witness and remove the primes in any $`m`$ of its original bands. Each resulting $`c'`$ divides $`x`$ and belongs to $`\mathcal C`$, since replacing $`m`$ primes changes the product by at most $`U^{J_0}`$ in either direction. Choose one removal for each distinct sum of the removed indices. For two different sums, the removed prime products are separated by a factor at least $`2^{s-m}>2`$. The resulting $`\gg_m h`$ intervals $`[D/c',2D/c')`$ are therefore pairwise disjoint. Their primes have total reciprocal sum bounded below.

The $`Q`$ lifts of $`x/M`$ have the form $`(x+jM)/(MQ)`$ modulo one. For each $`c'`$ above and $`b\in\mathcal B_{c'}`$, the lift is an actual center of speed $`MQ/(c'b)`$ when $`b\mid x+jM`$. By independence across the distinct primes, a fraction at least $`\eta_m>0`$ of lifts are actual centers. Use the count $`X`$ of hits $`\|vt\|\le1/N`$ retaining the widest interval at each center. Each such actual center gives projected radius at least $`D/(NM)`$. Hence its projection $`Y`$ is at least $`\eta_m`$ on the arc of that radius about each good $`x/M`$. More precisely $`Y`$ dominates the sum of these contributions even where arcs overlap, because the original centers at distinct projected points are distinct. These radii tend to zero because $`\log M\gg U`$ while $`\log D=O_m(Kh)`$.

Choose $`A>4/\eta_m`$. The mean is at most $`2/A`$, so on the union of these arcs the positive discrepancy is at least $`Y/2`$. Integrating gives

```math
\mathbb E|Y-\mathbb E Y|
  \gg_m \frac{MW}{h}\frac{D}{NM}
  \gg_m 1/A.
```

This proves the claimed obstruction, already at the level of the first absolute moment.
