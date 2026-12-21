# Finding a curve from common divisors

[Main results and proof index](README.md)

Write $`t(x,z)=\gcd(|x_1-z_1|,|x_2-z_2|)`$ for distinct integer points $`x,z`$. We call this the step between them.

**Sampling lemma.** Fix $`A\ge1`$ and $`\eta>0`$. For some integer $`h=h(A,\eta)`$ there is a deterministic rule sending a list of $`h`$ integer points in $`[-Y^A,Y^A]^2`$ to a nonzero integer polynomial in two variables of degree bounded in terms of $`A,\eta`$. Fix a point $`x`$ in that box, and a probability law on other integer points $`z`$ there such that

```math
\Pr(t(x,z)=t)\le Y^{-\eta/2}
  \qquad\text{for every } t.
```

If the $`h`$ points are drawn independently with that law, the output polynomial vanishes at $`x`$ with probability $`1-o(1)`$ uniformly in $`x`$ and the law. Only the sampled points and the fixed parameters are used by the rule.

**Proof.** Put $`d=\lceil 3\sqrt h\rceil`$. Take the first nonzero polynomial in a fixed ordering of integer polynomials of total degree at most $`d`$, coefficients of absolute value at most $`Y^{2Ad}`$, vanishing on every sampled point. Such a polynomial exists for large $`Y`$. Indeed the number of monomials $`m`$ exceeds $`2h`$. For the coefficient vectors with entries in $`[0,Y^{2Ad}]`$ the number of possible evaluation vectors is at most $`(2mY^{3Ad}+1)^h`$, smaller than the number of coefficient vectors. Subtract two giving the same evaluations. All values of the chosen polynomial on the box are at most $`mY^{3Ad}`$ in absolute value.

Let $`L`$ be the least common multiple of the steps already sampled, initially one. Since $`h`$ is fixed, $`L\le (2Y^A)^h`$. For a new step $`t`$ to satisfy $`t/(t,L)\le Y^{\eta/4}`$, it must be a product of a divisor of $`L`$ and a positive integer at most $`Y^{\eta/4}`$. There are at most $`Y^{\eta/4+o(1)}`$ possibilities by the elementary divisor bound. Thus with probability $`1-o(1)`$ each of the $`h`$ samples increases $`L`$ by a factor larger than $`Y^{\eta/4}`$.

The polynomial evaluated at $`x`$ is divisible by each of the steps, since the sampled point has both coordinates congruent to those of $`x`$ modulo its step. Hence the output vanishes at $`x`$ as soon as $`Y^{\eta h/4}>mY^{3Ad}`$. Choose $`h`$ fixed large enough for this, using $`d=O(\sqrt h)`$. This proves the lemma.

One useful consequence permits a common sampling space for many $`x`$. Suppose every such $`x`$ has a set of neighbors on which the uniform law satisfies the step bound, and these neighbors occupy at least a fraction $`\alpha`$ of an ambient set $`Z`$ in the box. A single list of $`h`$ independent uniform points of $`Z`$ produces a polynomial vanishing at any particular $`x`$ with probability at least $`(1-o(1))\alpha^h`$. This follows by requiring that every sample belongs to its neighbor set before applying the lemma.
