module

import Solution

#print axioms CoprimeOdd.coprime_sum_free_lower
#print axioms CoprimeOdd.coprime_sum_free_max_special
#print axioms CoprimeOdd.ordinary_sum_free_max
#print axioms CoprimeOdd.symmetric_removal
#print axioms CoprimeOdd.stability_of_free
#print axioms CoprimeOdd.imprimitive_partition
#print axioms CoprimeOdd.imprimitive_three_parts
#print axioms CoprimeOdd.transitive_three_parts
#print axioms CoprimeOdd.odd_alternating_upper
#print axioms CoprimeOdd.odd_alternating_ordinary_upper
#print axioms CoprimeOdd.odd_alternating_liminf_upper
#print axioms CoprimeOdd.odd_alternating_liminf_of_formula
#print axioms CoprimeOdd.coprime_sum_free_max_thirds
#print axioms CoprimeOdd.coprime_sum_free_max_comparison
#print axioms CoprimeOdd.coprime_sum_free_triangle
#print axioms CoprimeOdd.coprime_sum_free_five_rigidity
#print axioms CoprimeOdd.coprime_sum_free_five_stability
#print axioms CoprimeOdd.odd_alternating_blocks
#print axioms CoprimeOdd.odd_alternating_table_upper
#print axioms CoprimeOdd.coprime_sum_free_max_two_primes
#print axioms CoprimeOdd.coprime_sum_free_max_thirds_extra
#print axioms CoprimeOdd.coprime_sum_free_max_comparison_extra
#print axioms CoprimeOdd.coprime_sum_free_two_tests
#print axioms CoprimeOdd.coprime_sum_free_thin_support

/- Include the public library as well as the registered results above.
Definitions and auxiliary lemmas can use a subset of the allowed axioms. -/
open Lean in
run_cmd do
  let env ← getEnv
  let mut checked : Nat := 0
  for mod in env.header.moduleNames, data in env.header.moduleData do
    if (`CoprimeOdd).isPrefixOf mod || mod == `Solution then
      for d in data.constants do
        unless d.name.isInternal || isPrivateName d.name do
          let deps ← collectAxioms d.name
          for dep in deps do
            unless #[`propext, `Classical.choice, `Quot.sound].contains dep do
              throwError "{d.name} uses disallowed dependency {dep}"
          checked := checked + 1
  logInfo m!"Checked dependencies of {checked} public declarations"
