module

public import GroupCubes.Definitions
public import Mathlib.GroupTheory.Nilpotent
public import Mathlib.GroupTheory.SpecificGroups.Cyclic
public import Mathlib.Tactic

/-! Multiplication maps and cyclic quotients. -/
@[expose] public section
namespace GroupCubes

open Function
variable {G Q : Type*} [AddCommGroup G] [AddCommGroup Q]

lemma mem_mul {x : G} {n : ℕ} : x ∈ multiples G n ↔ ∃ y : G, n • y = x := Iff.rfl

lemma mul_sub {m n : ℕ} (h : m ∣ n) : multiples G n ≤ multiples G m := by
  obtain ⟨k, rfl⟩ := h
  rintro _ ⟨x, rfl⟩
  exact mem_mul.mpr ⟨k • x, (mul_smul m k x).symm⟩

lemma mul_mem (n : ℕ) (x : G) : n • x ∈ multiples G n := mem_mul.mpr ⟨x, rfl⟩

@[simp] lemma mem_extremal [Fintype G] {x : G} : x ∈ extremal G ↔
    x ∉ multiples G 2 ∨ (x ∈ multiples G 4 ∧ x ∉ multiples G 8) := by
  classical
  simp [extremal]

variable [Finite G]

omit [Finite G] in
lemma order_one {x : G} (h : addOrderOf x = 1) : x = 0 := by
  simpa [h] using addOrderOf_nsmul_eq_zero x

lemma coprime_smul {n : ℕ} (h : Nat.Coprime n (Nat.card G)) :
    Bijective (fun x : G => n • x) := by
  apply Injective.bijective_of_finite
  intro x y e
  change n • x = n • y at e
  have hd := addOrderOf_dvd_iff_nsmul_eq_zero.mpr
    (show n • (x - y) = 0 by rw [smul_sub, e, sub_self])
  exact sub_eq_zero.mp (order_one
    ((h.symm.of_dvd_left (addOrderOf_dvd_natCard _)).eq_one_of_dvd hd))

lemma triple_perm (h : ¬ 3 ∣ Nat.card G) : Bijective (fun x : G => (3:ℕ) • x) :=
  coprime_smul ((Nat.prime_three.coprime_iff_not_dvd).mpr h)

omit [Finite G] in
lemma ker_index [Finite Q] {f : G →+ Q} (hf : Surjective f) : f.ker.index = Nat.card Q := by
  rw [AddSubgroup.index_ker, AddMonoidHom.range_eq_top.mpr hf, AddSubgroup.card_top]

lemma eq_by_index {H K : AddSubgroup G} (h : H ≤ K) (e : H.index ≤ K.index) : H = K := by
  apply AddSubgroup.eq_of_le_of_card_ge h
  apply Nat.le_of_mul_le_mul_left _ H.index_pos
  exact (Nat.mul_le_mul_right _ e).trans (by rw [K.index_mul_card, H.index_mul_card])

lemma sylow_exists (G : Type*) [AddCommGroup G] [Finite G] :
    ∃ P : AddSubgroup G, (∃ k : ℕ, Nat.card P = 2 ^ k) ∧ ¬ 2 ∣ P.index := by
  let S : Sylow 2 (Multiplicative G) := Classical.arbitrary _
  have hc := IsPGroup.iff_card.mp S.isPGroup
  exact ⟨AddSubgroup.toSubgroup.symm S, hc, S.not_dvd_index⟩

/-- Hereditary numerical form of the cyclic Sylow condition. -/
def Small (G : Type*) [AddCommGroup G] : Prop :=
  ∀ k : ℕ, (multiples G (2^k)).index ≤ 2^k

lemma index_mul_eq (n : ℕ) :
    (multiples G n).index = Nat.card (nsmulAddMonoidHom (α := G) n).ker :=
  AddSubgroup.index_range

lemma CyclicSylowTwo.small (h : CyclicSylowTwo G) : Small G := by
  obtain ⟨P, hP, hi⟩ := sylow_exists G
  have := h P hP hi
  intro k
  rw [index_mul_eq]
  have incl (x : (nsmulAddMonoidHom (α := G) (2^k)).ker) : x.val ∈ P := by
    have hc := (Nat.prime_two.coprime_iff_not_dvd.mpr hi).pow_left k
    have hd := addOrderOf_dvd_iff_nsmul_eq_zero.mpr (show 2^k • x.val = 0 from x.property)
    let q := QuotientAddGroup.mk' P
    have ht : addOrderOf (q x.val) ∣ 2^k := (addOrderOf_map_dvd q x.val).trans hd
    have hp : addOrderOf (q x.val) ∣ P.index := by
      rw [AddSubgroup.index_eq_card]
      exact addOrderOf_dvd_natCard _
    exact (QuotientAddGroup.eq_zero_iff _).mp
      (order_one ((hc.of_dvd_left ht).eq_one_of_dvd hp))
  let f : (nsmulAddMonoidHom (α := G) (2^k)).ker →
      (nsmulAddMonoidHom (α := P) (2^k)).ker := fun x =>
    ⟨⟨x.val, incl x⟩, Subtype.ext x.property⟩
  refine (Nat.card_le_card_of_injective f (fun _ _ e =>
    Subtype.ext (congrArg (fun y => y.val.val) e))).trans ?_
  rw [IsAddCyclic.card_nsmulAddMonoidHom_ker]
  exact Nat.le_of_dvd (by positivity) (Nat.gcd_dvd_right ..)

lemma Small.sub (s : Small G) (H : AddSubgroup G) : Small H := by
  intro k
  have h := s k
  rw [index_mul_eq] at h ⊢
  let f : (nsmulAddMonoidHom (α := H) (2^k)).ker →
      (nsmulAddMonoidHom (α := G) (2^k)).ker :=
    fun x => ⟨x.val.val, congrArg Subtype.val x.property⟩
  exact (Nat.card_le_card_of_injective f (fun _ _ e =>
    Subtype.ext (Subtype.ext (Subtype.mk.inj e)))).trans h

omit [Finite G] in
lemma Small.two (s : Small G) : (multiples G 2).index ≤ 2 := s 1

lemma Small.unique_two (s : Small G) {H : AddSubgroup G} (h : H.index = 2) :
    multiples G 2 = H := by
  apply eq_by_index _ (h.symm ▸ s.two : (multiples G 2).index ≤ H.index)
  rintro _ ⟨x, rfl⟩
  simpa [h] using H.nsmul_index_mem x

lemma Small.cyclic (s : Small G) {f : G →+ Q} (hf : Surjective f)
    [Finite Q] (hq : ∃ k : ℕ, Nat.card Q = 2^k) : IsAddCyclic Q := by
  by_contra hn
  obtain ⟨H, K, hne, hH, hK⟩ := (IsAddPGroup.not_isAddCyclic_iff_exists_ne_index_eq_prime
    (IsAddPGroup.iff_card.mpr hq)).mp hn
  apply hne
  apply AddSubgroup.comap_injective hf
  exact (s.unique_two ((H.index_comap_of_surjective hf).trans hH)).symm.trans
    (s.unique_two ((K.index_comap_of_surjective hf).trans hK))

omit [Finite G] in
lemma cyclic_map {n : ℕ} (H : AddSubgroup G) (h : H.index = n)
    (hc : IsAddCyclic (G ⧸ H)) :
    ∃ f : G →+ ZMod n, Surjective f ∧ f.ker = H := by
  rw [AddSubgroup.index_eq_card] at h
  subst n
  let e := (zmodAddCyclicAddEquiv hc).symm
  refine ⟨e.toAddMonoidHom.comp (QuotientAddGroup.mk' H),
    e.surjective.comp (QuotientAddGroup.mk'_surjective H), ?_⟩
  ext x
  exact (map_eq_zero_iff e e.injective).trans (QuotientAddGroup.eq_zero_iff _)

lemma dyadic_map (s : Small G) {n k : ℕ} (e : n = 2^k) (H : AddSubgroup G)
    (h : H.index = n) : ∃ f : G →+ ZMod n, Surjective f ∧ f.ker = H := by
  apply cyclic_map H h
  exact s.cyclic (QuotientAddGroup.mk'_surjective H)
    ⟨k, H.index_eq_card.symm.trans (h.trans e)⟩

lemma Small.dyadic_ker (s : Small G) {n k : ℕ} (e : n = 2^k)
    {f : G →+ ZMod n} (hf : Surjective f) [NeZero n] :
    multiples G n = f.ker := by
  apply eq_by_index
  · rintro _ ⟨x, rfl⟩
    change f (n • x) = 0
    rw [map_nsmul, nsmul_eq_mul, ZMod.natCast_self, zero_mul]
  rw [ker_index hf, Nat.card_eq_fintype_card, ZMod.card, e]
  exact s k

end GroupCubes
