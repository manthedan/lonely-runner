# Finite checks and boundaries

Run from this folder with Python 3. The retained dependency is the exact circle-interval evaluator in the project's native/oracle.py, resolved relative to this folder.

~~~sh
python3 -OB ../../../../check_verifier_ast.py --strict verify.py
python3 -OB -S verify.py | cmp - results.txt
(cd ../.. && sha256sum -c manifest.sha256)
~~~

1. The program checks 25,716 Farey cells and 272 list lengths against the exact interval union. At 632 individual reduced rows it checks the cancellation in A6 for every encountered nonzero residual and the cost on each band. These include repeated prime factors, integral speeds and numerators beyond the squared race size.
2. For four small races all allocations are checked against the greedy choice. The selected primitive lists are then evaluated independently over the full circle. The 153 combinations at N=17 in the displayed pool give strict lengths on both sides of the ideal allocation value. In particular the value in (4) **cannot be used as an exact finite lower bound without the error**. This test does not search all speeds.
3. The 21 unmodified prefix examples include a complete progression and several different multipliers. Two lose more than suggested by using the trimmed zero residuals, and three have multiple orders whose zero residuals change a finite calculation. Both effects matter before the limit. The 84 Chinese remainder examples check the batch construction, prime charges and the specified strict witness of D4. No enumeration of a huge period is used in that last test.
4. Test development exposed several mistaken expectations in synthetic fixtures. The length cut off at N=17 is $`2/119`$, and the untrimmed label 30 requires a prime beyond 2, 3 and 5. An initial descending chain of consecutive products made its duplicate constraints redundant, so the revised fixture includes a product on a pair and independent high labels. The construction has odd N when $`m=1`$, since prime two then belongs to the first batch. The displayed results use the corrected expectations. These test changes did not alter the mathematical statements.
5. The project’s earlier finite counterexample to a particular Farey inference at $`N=101`$ concerns a multiple of an order. A6 explicitly separates residual zero and A7 prices it, so that example cannot be dismissed as a generic nonzero contact. The statements here concern length and relative length. They yield no criterion for survival at a specified equality point and no general reduction to the prefix hypothesis.
