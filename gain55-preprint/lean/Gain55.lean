import Gain55.PairingQuadrature
import Gain55.Quadrature
import Gain55.PairingCharge
import Gain55.PairingGeometry
import Gain55.Discount
import Gain55.Bounds
import Gain55.SelectedBounds
import Gain55.PairCost
import Gain55.SmallPrime
import Gain55.BoxData
import Gain55.WeightedDivisibility
import Gain55.DivisorComparison
import Gain55.LocalExpansion
import Gain55.Kernels
import Gain55.ProfileTables
import Gain55.ProfileData
import Gain55.TransportGrid
import Gain55.TransportCount
import Gain55.TransportError
import Gain55.PrimeShift
import Gain55.PrimeCaps
import Gain55.ChargeSums
import Gain55.ChargeTests
import Gain55.ChargeCount
import Gain55.ChargeCenter
import Gain55.ChargeRow
import Gain55.ChargeJoint
import Gain55.TableTests
import Gain55.PrimeJoint
import Gain55.PrimeCapData
import Gain55.PrimeCapRows
import Gain55.ExteriorRows
import Gain55.ExteriorShift
import Gain55.ExteriorTables
import Gain55.ExteriorChecks
import Gain55.EulerDefs
import Gain55.EulerProductLocal
import Gain55.EulerProductVolume
import Gain55.EulerProduct
import Gain55.EulerProductTail
import Gain55.EulerProductCover
import Gain55.HighDefs
import Gain55.HighMass
import Gain55.HighGraphRow
import Gain55.HighGraphMixed
import Gain55.HighGraph
import Gain55.HighEntry
import Gain55.RowsDefs
import Gain55.RowsData
import Gain55.RowsGeometry
import Gain55.RowsValid
import Gain55.RowsCover
import Gain55.Reduction
import Gain55.LatticeLowDefs
import Gain55.LatticeLowBasic
import Gain55.LatticeLowFinite
import Gain55.LatticeLowCells
import Gain55.LatticeLowTransport
import Gain55.LatticeLow
import Gain55.LatticeMixedDefs
import Gain55.LatticeMixedKernel
import Gain55.LatticeMixedFinite
import Gain55.LatticeMixedTransport
import Gain55.LatticeMixed
import Gain55.LatticeMixedChecks
import Gain55.LatticeMixedTree
import Gain55.LatticeMixedMesh
import Gain55.LatticeMixedMeshAux
import Gain55.ArrangeTables
import Gain55.Arrange
import Gain55.ArrangeSound
import Gain55.ArrangeCertMain
import Gain55.ArrangeCover
import Gain55.ArrangeMain
import Gain55.ArrangeCertLargeA
import Gain55.ArrangeCertLargeB
import Gain55.ArrangeCertLargeC
import Gain55.ArrangeCertLargeD
import Gain55.ArrangeCertLargeE
import Gain55.ArrangeCertLargeF
import Gain55.ArrangeCertLargeG
import Gain55.ArrangeCertJoint2
import Gain55.ArrangeCertJoint3a
import Gain55.ArrangeCertJoint3b
import Gain55.ArrangeCertJoint5A
import Gain55.ArrangeCertJoint5B
import Gain55.ArrangeCertJoint7A
import Gain55.ArrangeCertJoint7B
import Gain55.ArrangeCaps
import Gain55.LatticeLowTree
import Gain55.LatticeLowTreeCert
import Gain55.LatticeLowMesh
import Gain55.LatticeLowMeshData
import Gain55.LatticeLowMeshSizeA
import Gain55.LatticeLowMeshSize
import Gain55.LatticeMixedSizeLanes
import Gain55.LatticeMixedSizeEval
import Gain55.LatticeMixedSizeForm
import Gain55.LatticeMixedSizeCount
import Gain55.LatticeMixedSizeCheck
import Gain55.LatticeMixedSizeData
import Gain55.LatticeMixedSizeRunA
import Gain55.LatticeMixedSizeRunB
import Gain55.LatticeMixedSize
import Gain55.ScalarDefs
import Gain55.ScalarVolumeDefs
import Gain55.ScalarVolumeExp
import Gain55.ScalarVolumeDensity
import Gain55.ScalarVolumeFactor
import Gain55.ScalarVolumeTables
import Gain55.ScalarVolumeRow
import Gain55.ScalarVolumeRows0
import Gain55.ScalarVolumeRows1
import Gain55.ScalarVolumeRows2
import Gain55.ScalarVolumeRows3
import Gain55.ScalarVolumeRows4
import Gain55.ScalarVolumeRows5
import Gain55.ScalarVolumeRows6
import Gain55.ScalarVolumeRows7
import Gain55.ScalarVolume
import Gain55.ScalarLocalEval
import Gain55.ScalarLocalSpec
import Gain55.ScalarLocalSound
import Gain55.ScalarLocalPrime
import Gain55.ScalarLocalRow
import Gain55.ScalarLocalData
import Gain55.ScalarLocalTable
import Gain55.ScalarLocalChecksA
import Gain55.ScalarLocalChecksB
import Gain55.ScalarLocal
import Gain55.Comparison

/-!
Partial formal companion for the 5.5 percent computational preprint.

The conclusion for at most eight speeds is unconditional. For larger sets
we prove necessary conditions for a putative counterexample. The inequality (34)
is still open. In Gain55/Comparison.lean it is the one hypothesis of a conditional
general bound.
-/

open MeasureTheory
noncomputable section
namespace LonelyRunner.Gain55
open DoubleGap DoubleGap.CommonShift

variable {V : Finset ℕ}

/-- The actual radius, with no defined abbreviation for distance or good time. -/
theorem up_to_eight (h2 : 2 ≤ V.card) (h8 : V.card ≤ 8) (hp : ∀ v ∈ V, 0 < v) :
    1/100000000000000 <
      volume.real {t ∈ Set.Icc (0:ℝ) 1 | ∀ v ∈ V,
        211/(400*V.card) < |(v:ℝ)*t - (round ((v:ℝ)*t) : ℝ)|} :=
  small_case h2 h8 hp

/-- Equations (10) and (13), including the retained overlap, for every power.
In this file n is the real scale N in the paper. -/
def power_estimates (n : ℝ) (V : Finset ℕ) (p k : ℕ) : Prop :=
  let A := mult (p^(k+1)) V
  let C := charge n V A
  let q := fracN n A
  let a := fracN n (exc (p^(k+1)) V)
  let R := S n V p (k+1)
  a - 0.055 + excess n A - 2 * holes n V ≤ R ∧
  R ≤ p / ((p:ℝ)-1) * a^2 ∧
  a + 0.055 - min (2*C + 2*J n V) (C + 2*J n V + p*q/(4*((p:ℝ)-1))) -
    4*holes n V ≤ R ∧
  max 0 (C - 0.055 + J n V - holes n V) ≤ excess n A

/-- What follows from the small-measure hypothesis in §§2,4.
This is a necessary condition. It does not assert that the hypothesis
is impossible for arbitrary cardinality. -/
theorem necessary (hv : 2 ≤ V.card) (hp : ∀ v ∈ V, 0 < v)
    (hl : volume.real {t ∈ Set.Icc (0:ℝ) 1 | ∀ v ∈ V,
      211/(400*V.card) < |(v:ℝ)*t - (round ((v:ℝ)*t) : ℝ)|} ≤ 1/100000000000000) :
    let n := scale V
    9 ≤ V.card ∧ Almost n V ∧
      (∃ G : ℕ, Core n V G ∧ ∀ p : ℕ, p.Prime →
        ∃ k : ℕ, p^k ∣ G ∧ fracN n (exc (p^k) V) ≤ 0.063 ∧
          fracN n (mult (p^(k+1)) V) < 1/(p:ℝ) + 0.118) ∧
      (∀ p k : ℕ, p.Prime → power_estimates n V p k) := by
  have H := almost_of_small hv hp hl
  obtain ⟨G,hG⟩ := H.core
  refine ⟨?_,H,⟨G,hG,fun _ h => H.first_power hG h⟩,fun p k h => ?_⟩
  · by_contra! h
    exact (not_lt.mpr hl) (up_to_eight hv (by omega) hp)
  · exact ⟨H.shift_lower h k,H.shift_upper h k,H.shift_retained h k,H.mult_excess _⟩

end LonelyRunner.Gain55
