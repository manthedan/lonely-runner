# What can happen on larger grids

[Main results and proof index](README.md)

We give two constructions at the balanced scale $`r=Y`$. Take $`Y`$ integral. Use the $`Y^3`$ distinct lines

```math
y=a x+b,\qquad
1\le a\le Y,\qquad 1\le b\le Y^2
```

with $`a,b`$ integers. For a set $`S\subseteq[1,Y]\cap\mathbb Z`$ use points $`(x,y)`$ with $`x\in S`$ and $`1\le y\le2Y^2`$ integral. Every line contains exactly $`|S|`$ of these points. The number of points is $`2Y^2|S|`$. With $`|S|=Y^{1-o(1)}`$ this gives $`Y^{4-o(1)}`$ incidences. If equal numbers are desired one may pad the smaller list to the larger size. Extra lines may have new directions.

## 1. Rational coordinates

Use $`S=[1,Y]\cap\mathbb Z`$ and $`Q=2Y^2`$. Make the injective change

```math
(u,v)=\left(\frac1{Q+x},\frac y{Q+x}\right).
```

The coordinates have rational heights at most $`3Y^2`$, and the line equations are now

```math
v=(b-aQ)u+a.
```

The $`Y^3`$ slopes are distinct by the choice of $`Q`$. All original incidences persist. Multiplication of both coordinates by a large common denominator gives an integer example with distinct directions, at a cost in the box size.

## 2. Integer coordinates

Even the following size can violate [the concentration conclusion](README.md#1-a-concentration-theorem). For any function $`K(Y)\to\infty`$ the box can be taken to have side

```math
\exp\!\left((\log Y)^{K(Y)}\right).
```

Here parallel classes of size $`Y`$ suffice. Take $`Q=0`$ in the same change. After multiplication of both coordinates by a positive integer $`L`$, the lines have equations $`v=b u+L a`$. We need $`|S|=Y^{1-o(1)}`$ positive divisors of $`L`$ through $`Y`$.

Put $`k=\min(K(Y)/2,\sqrt{\log Y})`$, $`B=(\log Y)^k`$ and take $`L`$ to be the product of the primes through $`B`$. Use for $`S`$ all products of exactly $`m=\lfloor\log Y/\log B\rfloor`$ distinct such primes. They lie in $`[1,Y]`$. We have $`\pi(B)\gg B/\log B`$, for instance by bounding the central binomial coefficient at $`2n\le B<2n+2`$ from below by $`4^n/(2n+1)`$ and from above by $`(2n)^{\pi(B)}`$, since each prime contributes at most one factor at each prime power through $`2n`$. Thus

```math
|S|=\binom{\pi(B)}m\ge (\pi(B)/m)^m
  \ge \exp\big(m(\log B-O(\log\log Y))\big)
  = Y^{1-o(1)}.
```

The coordinates after scaling are integers of size at most $`2Y^2 L`$. This fits the claimed box since $`\log L\le B\log B`$. Each of the $`Y^2`$ directions contains $`Y`$ lines and contributes only $`Y|S|`$ incidences, so $`Y^{1+o(1)}`$ directions see a vanishing proportion. This example leaves open how far the upper bound can be extended within the range of fixed powers of $`\log Y`$ in the exponent.
