module

public import PoissonGaps.Cyclic
public import Mathlib.Data.Finset.Sort

@[expose] public section
open Finset
namespace PoissonGaps

variable {k v : ℕ} {A : Finset (ZMod v)}

/-- Sort least representatives and continue the sorted list through all
nonnegative translates. The range consists of exactly the lifts of the set. -/
theorem enumerate [NeZero v] (hk : 0 < k) (ha : A.card = k) :
    ∃ y : ℕ → ℕ, StrictMono y ∧ (∀ i, y (i+k) = y i+v) ∧
      (∀ i < k, y i < v) ∧ (∀ i, (y i : ZMod v) ∈ A) ∧
      (∀ b : ℕ, (b : ZMod v) ∈ A → ∃ i, y i = b) := by
  let s := A.image ZMod.val
  have hs : s.card = k := (card_image_of_injective _ (ZMod.val_injective v)).trans ha
  let r := s.orderEmbOfFin hs
  have hr (i : Fin k) : r i < v ∧ (r i : ZMod v) ∈ A := by
    obtain ⟨a,hmem,he⟩ := mem_image.mp (s.orderEmbOfFin_mem hs i)
    change a.val = r i at he
    rw [← he,ZMod.natCast_zmod_val]
    exact ⟨a.val_lt,hmem⟩
  let f := fun i : ℕ ↦ (⟨i%k,Nat.mod_lt i hk⟩ : Fin k)
  let y := fun i : ℕ ↦ r (f i) + v*(i/k)
  have base (i : ℕ) (hi : i < k) : y i = r ⟨i,hi⟩ := by
    simp [y, f, Nat.mod_eq_of_lt hi, Nat.div_eq_of_lt hi]
  have period (i : ℕ) : y (i+k) = y i + v := by
    simp [y, f, Nat.add_mod_right, Nat.add_div_right _ hk, mul_add, add_assoc]
  refine ⟨y,?_,period,fun i hi ↦ by rw [base i hi]; exact (hr _).1,?_,?_⟩
  · intro i j hij
    rcases (Nat.div_le_div_right (c := k) hij.le).eq_or_lt with he|he
    · have hm : f i < f j := by
        change i%k < j%k
        have ha' := Nat.mod_add_div i k
        rw [he] at ha'
        have hb := Nat.mod_add_div j k
        omega
      unfold y
      rw [he]
      exact Nat.add_lt_add_right (r.strictMono hm) _
    · have hle := Nat.mul_le_mul_left v (show i/k+1 ≤ j/k from he)
      rw [Nat.mul_succ] at hle
      have hlt := (hr (f i)).1
      unfold y
      omega
  · intro i
    simp only [y, Nat.cast_add, Nat.cast_mul, ZMod.natCast_self, zero_mul, add_zero]
    exact (hr _).2
  · intro b hb
    have hm : (b : ZMod v).val ∈ s := mem_image_of_mem _ hb
    have hmem : (b : ZMod v).val ∈ Set.range r := by
      rw [show Set.range r = (s : Set ℕ) from s.range_orderEmbOfFin hs]
      exact hm
    obtain ⟨i,hi⟩ := hmem
    refine ⟨i.val + (b/v)*k,?_⟩
    unfold y f
    simp only [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt i.isLt, Nat.add_mul_div_right _ _ hk,
      Nat.div_eq_of_lt i.isLt, zero_add, Fin.eta, hi, ZMod.val_natCast, Nat.mod_add_div]

theorem lift_perfect {A : Finset (ZMod (k*k-k+1))} (hk : 0 < k) (ha : A.card = k)
    (hp : PerfectDifferences A) :
    ∃ y : ℕ → ℕ, Lifted k y ∧ (∀ i, (y i : ZMod (k*k-k+1)) ∈ A) ∧
      (∀ b : ℕ, (b : ZMod (k*k-k+1)) ∈ A → ∃ i, y i = b) := by
  obtain ⟨y,hy,hs,hl,hm,hr⟩ := enumerate hk ha
  refine ⟨y,⟨hy,hs,?_⟩,hm,hr⟩
  intro d hd hd'
  have hne : (d : ZMod (k*k-k+1)) ≠ 0 := by
    intro he
    apply_fun ZMod.val at he
    rw [ZMod.val_natCast_of_lt hd', ZMod.val_zero] at he
    omega
  obtain ⟨⟨a,b⟩,⟨ham,hbm,hab⟩,hu⟩ := hp _ hne
  change b-a = d at hab
  obtain ⟨i,hi⟩ := hr a.val (by rwa [ZMod.natCast_zmod_val])
  have hik : i < k := by
    by_contra! h
    have he := hy.monotone h
    have hs0 := hs 0
    rw [zero_add] at hs0
    have ha' := a.val_lt
    omega
  obtain ⟨j,hj⟩ := hr (y i+d) (by
    rw [Nat.cast_add,hi,ZMod.natCast_zmod_val,add_comm a,← sub_eq_iff_eq_add.mp hab]
    exact hbm)
  have hij : i < j := hy.lt_iff_lt.mp (by omega)
  refine ⟨(i,j),⟨hik,hij,hj⟩,?_⟩
  rintro ⟨u,w⟩ ⟨(hul : u < k),_,(hew : y w = y u+d)⟩
  have he := hu (y u,y w) ⟨hm u,hm w,by simp [hew]⟩
  have hea : (y u : ZMod (k*k-k+1)) = a := congrArg Prod.fst he
  apply_fun ZMod.val at hea
  rw [ZMod.val_natCast_of_lt (hl u hul)] at hea
  have eu := hy.injective (hea.trans hi.symm)
  exact Prod.ext eu (hy.injective (by dsimp; rw [hew,eu,hj]))

theorem residue_gap {A : Finset (ZMod (k*k-k+1))} (hk : 100000 ≤ k) (ha : A.card = k)
    (hp : PerfectDifferences A) :
    ∃ a d, CyclicGap A a d ∧ 380037*k < 250000*d := by
  have hk' : 0 < k := by omega
  obtain ⟨y,hp',hm,hr⟩ := lift_perfect hk' ha hp
  obtain ⟨i,_,hg⟩ := cycle_gap hk hp'
  have he := hp'.1 (Nat.lt_succ_self i)
  have hle := hp'.1.monotone (show i+1 ≤ i+k by omega)
  rw [hp'.2.1] at hle
  refine ⟨y i,y (i+1)-y i,⟨hm i,by omega,by omega,?_,?_⟩,hg⟩
  · rw [← Nat.cast_add, Nat.add_sub_of_le he.le]
    exact hm _
  · intro e h1 h2 h3
    obtain ⟨j,hj⟩ := hr (y i+e) (by rwa [Nat.cast_add])
    have a : i < j := hp'.1.lt_iff_lt.mp (by omega)
    have b : j < i+1 := hp'.1.lt_iff_lt.mp (by omega)
    omega

end PoissonGaps
