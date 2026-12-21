# Checking the switched records

[Main results and proof index](README.md)

Run [the finite checks](check.py) on Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script chooses labels $`x=G u_b u_c h`$, $`y=G u_c Y`$ and $`z=G u_b Z`$, and varies the normal subject to integrality and primitivity. Within each group at fixed $`x,y,b`$ it tests signed displacements and the branches of (9)–(10) in [the proof](proof.md#4-switching-the-pair). The checks include 1,584 such groups, 269,775 lifts, 255,147 with $`\gamma>1`$ and 149,886 with negative new displacement. Among individual denominator comparisons 217,520 give a proper divisor as the new denominator. In 25,569 changes, counted before choosing a branch, some new branch has multiple preimages.

The last tests check the weighted Cauchy inequality over prime residues 4,752 times and preservation of the prime divisor after normalization in 8,966 ordered comparisons. The tests illustrate the identities at finite scales without assuming the asymptotic size separations of the theorem.
