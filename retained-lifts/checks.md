# Finite checks

[Main results and proof index](README.md)

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_lifts.py
python3 -IB check_ratios.py
```

These exact finite calculations test parts of the proof and examples of the resulting estimates. They do not establish the limiting theorems.

## 1. Lifts and conditional probabilities

[The lift check](check_lifts.py) partitions the projected circle at all ordinary hit endpoints. A rational midpoint represents each cell, with each lift evaluated by integer arithmetic. It tests both the original smallest-speed election and a choice that retains even gcds among the multiples, allowing several intervals per center. It checks the digit dependence of the marks, the positive association in the monotone case, the conditional deficits in (14), and their bounds by charging only the first group giving a hit. For the estimate with an exponential it uses $`\log 2>0.693147`$ and $`e^{-x}\le(1+x/64)^{-64}`$ for $`x\ge0`$ to give a rational upper approximation to the required lower bound before charging the shared-center and digit errors.

There are 160 lists with a specified order of the primes, 10,751 cells and 187,745 lifts. The association inequality is strict in 1,859 instances. The digit tests include 75,936 conditional deficits, of which 5,179 are positive. In 115 cases the lower bound using the actual integrated deficits is positive.

## 2. Arithmetic at equal centers

[The arithmetic check](check_ratios.py) tests 30,114 lcm cuts and computes the equal-center denominator relation for 28,709 shared centers of 11,129 separated pairs. The fourth-power gcd conclusion applies at 18,248 centers in this test. The polynomial calculations use a quadratic variable left after one side is frozen, with the layer content and observing divisor combined by lcm. They check 2,160 residue counts and 56,970 reduced ratio identities, including the divisibility conditions at 201,330 shared numerators.
