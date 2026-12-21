module

public import CoprimeOdd.ThirdCount
public import CoprimeOdd.ThirdKneser

/-!
# Separating one prime from the other tests

Let S and B be occupied parts of the zero and one classes. For any
z ∈ S, every representation y + z ∈ B with y ∈ B must fail one of two
tests, the first prime P or the union R of the remaining primes.
If z avoids P, a representation with both endpoints outside P gives
two disjoint translates of B outside R, each missing S. Otherwise every
representation uses an endpoint in P ∩ R, a much smaller set.
-/

@[expose] public section
namespace CoprimeOdd.ThirdsSplit
open Finset
open scoped Pointwise

variable {G : Type} [AddCommGroup G] [DecidableEq G]
  {S B T P R : Finset G}

def Blocked (S B P R : Finset G) : Prop :=
  ∀ y ∈ B, ∀ z ∈ S, y + z ∈ B →
    (y ∈ P ∧ z ∈ P ∧ y+z ∈ P) ∨ (y ∈ R ∧ z ∈ R ∧ y+z ∈ R)

lemma two_translates (hs : S ⊆ T) (hd : B - B ⊆ T)
    (hf : Blocked S B P R) {z v : G} (hz : z ∈ S) (hn : z ∉ P)
    (hv : v ∈ B) (hu : v+z ∈ B) (hvn : v ∉ P) (hun : v+z ∉ P) :
    #S + 2 * #B ≤ #T + 2 * #(B ∩ R) := by
  let D := fun x : G => (B \ R).image (· - x)
  have he (x : G) (hx : x ∈ B) (hnx : x ∉ P) : D x ⊆ T \ S := by
    intro d h
    obtain ⟨y,hy,rfl⟩ := mem_image.mp h
    obtain ⟨hy,hr⟩ := mem_sdiff.mp hy
    refine mem_sdiff.mpr ⟨hd (mem_sub.mpr ⟨_,hy,_,hx,rfl⟩),fun hys => ?_⟩
    have h := hf x hx _ hys (by rwa [add_sub_cancel])
    rw [add_sub_cancel] at h
    exact h.elim (fun h => hnx h.1) (fun h => hr h.2.2)
  have disj : Disjoint (D v) (D (v+z)) := by
    apply disjoint_left.mpr
    intro d h k
    obtain ⟨x,hx,rfl⟩ := mem_image.mp h
    obtain ⟨y,hy,heq⟩ := mem_image.mp k
    have he : x+z = y := by
      rw [← sub_eq_zero] at heq ⊢
      simp only [show x+z-y = -(y-(v+z)-(x-v)) by abel,heq,neg_zero]
    obtain ⟨hx,hr⟩ := mem_sdiff.mp hx
    exact (hf x hx z hz (he.symm ▸ (mem_sdiff.mp hy).1)).elim
      (fun h => hn h.2.1) (fun h => hr h.1)
  have hc := card_le_card (union_subset (he _ hv hvn) (he _ hu hun))
  have hf' (x : G) : #(D x) = #(B \ R) := card_image_of_injective _ sub_left_injective
  rw [card_union_of_disjoint disj,hf',hf'] at hc
  have := card_sdiff_add_card_inter B R
  have := card_sdiff_add_card_eq_card hs
  omega

private lemma endpoint_count {z : G} (hf : Blocked S B P R)
    (hz : z ∈ S) (hn : z ∉ P)
    (h : ∀ v ∈ B, v + z ∈ B → v ∈ P ∨ v + z ∈ P) :
    #(B.filter fun y => y+z ∈ B) ≤ 2 * #(B ∩ (P ∩ R)) := by
  let U := B ∩ (P ∩ R)
  have sub : (B.filter fun y => y+z ∈ B) ⊆ U ∪ U.image (· - z) := by
    intro v hv
    obtain ⟨hv,hu⟩ := mem_filter.mp hv
    have hr := (hf _ hv _ hz hu).resolve_left (fun k => hn k.2.1)
    rcases h _ hv hu with hp|hp
    · exact mem_union_left _ (mem_inter.mpr ⟨hv,mem_inter.mpr ⟨hp,hr.1⟩⟩)
    · exact mem_union_right _ (mem_image.mpr
        ⟨_,mem_inter.mpr ⟨hu,mem_inter.mpr ⟨hp,hr.2.2⟩⟩,add_sub_cancel_right ..⟩)
  rw [two_mul]
  exact (card_le_card sub).trans ((card_union_le ..).trans (Nat.add_le_add_left card_image_le _))

/-- A two-part budget. Only the overlaps between the two tests are
charged twice beyond the combined budget. -/
lemma split_count [Fintype G] {a b c : ℕ} (hs : S ⊆ T) (hd : B - B ⊆ T)
    (ht : ∀ x ∈ T, ∀ y ∈ T, x+y ∈ T) (hf : Blocked S B P R)
    (hsp : #(S ∩ P) ≤ a) (hsr : #(S ∩ R) ≤ b) (hsc : #(S ∩ (P ∩ R)) ≤ c)
    (hbp : #(B ∩ P) ≤ a) (hbr : #(B ∩ R) ≤ b) (hbc : #(B ∩ (P ∩ R)) ≤ c)
    (hb : 2 * #B ≤ #T + a + b) :
    #S + 2 * #B ≤ #T + max (max (2*a) (a+b+2*c)) (max (2*b) (#T / (#T).minFac)) := by
  have hU := card_le_card (union_subset hs hd)
  have hC := card_union_add_card_inter S (B - B)
  rcases B.eq_empty_or_nonempty with h|h
  · rw [h,card_empty]
    have := card_le_card hs
    omega
  let D := S ∩ (B - B)
  rcases D.eq_empty_or_nonempty with h0|⟨d,hd'⟩
  · change _ + #D = _ at hC
    rw [h0,card_empty] at hC
    by_cases hh : B - B = T
    · rw [hh] at hC hU
      omega
    · have := difference_size h ht hd hh
      omega
  have hD : D ⊆ (S ∩ P) ∪ (S ∩ R) := by
    intro z hz
    obtain ⟨hz,hrep⟩ := mem_inter.mp hz
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_sub.mp hrep
    rcases hf _ hv _ hz (by rwa [add_sub_cancel]) with h|h
    · exact mem_union_left _ (mem_inter.mpr ⟨hz,h.2.1⟩)
    · exact mem_union_right _ (mem_inter.mpr ⟨hz,h.2.1⟩)
  have hall : #D ≤ a+b := (card_le_card hD).trans
    ((card_union_le ..).trans (Nat.add_le_add hsp hsr))
  change _ + #D = _ at hC
  by_cases hp : D ⊆ P
  · by_cases hr : D ⊆ R
    · have ht' : #D ≤ c := (card_le_card (show D ⊆ S ∩ (P ∩ R) from
        subset_inter inter_subset_left (subset_inter hp hr))).trans hsc
      obtain ⟨hdS,hdB⟩ := mem_inter.mp hd'
      have ht'' : #(B.filter fun y => y+d ∈ B) ≤ a+b := by
        refine (card_le_card (show (B.filter fun y => y+d ∈ B) ⊆ (B ∩ P) ∪ (B ∩ R) from
          ?_)).trans ((card_union_le ..).trans (Nat.add_le_add hbp hbr))
        intro y hy
        obtain ⟨hy,hy'⟩ := mem_filter.mp hy
        exact (hf _ hy _ hdS hy').elim
          (fun k => mem_union_left _ (mem_inter.mpr ⟨hy,k.1⟩))
          (fun k => mem_union_right _ (mem_inter.mpr ⟨hy,k.1⟩))
      have := difference_overlap hdB
      omega
    · obtain ⟨z,hz,hzn⟩ := not_subset.mp hr
      have ht' : #D ≤ a := (card_le_card
        (show D ⊆ S ∩ P from subset_inter inter_subset_left hp)).trans hsp
      obtain ⟨hzS,hzB⟩ := mem_inter.mp hz
      have ht'' : #(B.filter fun y => y+z ∈ B) ≤ a := by
        refine (card_le_card ?_).trans hbp
        intro y hy
        obtain ⟨hy,hy'⟩ := mem_filter.mp hy
        exact mem_inter.mpr ⟨hy,((hf _ hy _ hzS hy').resolve_right (fun h => hzn h.2.1)).1⟩
      have := difference_overlap hzB
      omega
  obtain ⟨z,hz,hzn⟩ := not_subset.mp hp
  obtain ⟨hzS,hzB⟩ := mem_inter.mp hz
  by_cases he : ∀ v ∈ B, v + z ∈ B → v ∈ P ∨ v + z ∈ P
  · have := (endpoint_count hf hzS hzn he).trans (Nat.mul_le_mul_left _ hbc)
    have := difference_overlap hzB
    omega
  push Not at he
  obtain ⟨v,hv,hu,hvn,hun⟩ := he
  have := two_translates hs hd hf hzS hzn hv hu hvn hun
  omega

end CoprimeOdd.ThirdsSplit
