module
public import WindowForcing.Weights

@[expose] public section
noncomputable section
open Finset MeasureTheory
open scoped Classical
namespace WindowForcing
variable {N H D M b s v x y z u' d a n m p : ℕ} {V : Finset ℕ}

lemma reflected (hn : 3 ≤ N) (hV : Bounded V H) (hp : p.Prime)
    (h : 2 * N + H ≤ 2 * p) (r : p < 2 * N) (z : K N V p = 0)
    (l : 0 < a) (u : 2 * a ≤ H) (e : a ∉ V) : p - a ∈ V := by
  by_contra t
  have g : p ∉ V := fun hp => by have := (hV _ hp).2; omega
  have w := (mediant hV l (show a < p - a by omega) (show p = a + (p - a) by omega)
    (by omega) (by omega) r).mpr ⟨e, t, g⟩
  have f := units_mem.mpr ⟨show a < p by omega,
    (Nat.coprime_of_lt_prime l.ne' (by omega) hp).symm⟩
  exact (witness_pos (by omega) hp.pos f w).ne' z

lemma excess (V : Finset ℕ) (x : ℕ) :
    (V \ Ioc 0 x).card + x = (Ioc 0 x \ V).card + V.card := by
  have b := card_sdiff_add_card_inter V (Ioc 0 x)
  have c := card_sdiff_add_card_inter (Ioc 0 x) V
  rw [inter_comm, Nat.card_Ioc, Nat.sub_zero] at c
  omega

lemma rigid (hn : 3 ≤ N) (hV : Bounded V H) (size : V.card ≤ N)
    {q r : ℕ} (hp : p.Prime) (hq : q.Prime) (hr : r.Prime) (pq : p < q) (qr : q < r)
    (h : 2 * N + H ≤ 2 * p) (u : r < 2 * N)
    (z : ∀ M ∈ Ico 1 N ∪ {p, q, r}, K N V M = 0) : Ico 1 N ⊆ V := by
  let E := Ioc 0 (N - 1) \ V
  let F := V \ Ioc 0 (N - 1)
  have small : ∀ i ∈ E, 0 < i ∧ 2 * i ≤ H ∧ i ∉ V := by
    intro i hi
    obtain ⟨g, t⟩ := mem_sdiff.mp hi
    obtain ⟨l, w⟩ := mem_Ioc.mp g
    refine ⟨l,?_, t⟩
    by_contra! s
    have a := zero_band l (show i < N by omega) ((free_double hV s).mpr t)
    rw [z i (mem_union_left _ (mem_Ico.mpr (by omega)))] at a
    exact (Nat.totient_pos.mpr l).ne a
  have images : ∀ j ∈ ({p, q, r} : Finset ℕ), ∀ i ∈ E, j - i ∈ F := by
    intro j hj i hi
    obtain ⟨l, w, t⟩ := small i hi
    have g := z j (mem_union_right _ hj)
    simp only [mem_insert, mem_singleton] at hj
    have prime : j.Prime := by rcases hj with rfl|rfl|rfl <;> assumption
    exact mem_sdiff.mpr ⟨reflected hn hV prime (by omega) (by omega) g l w t,
      by rw [mem_Ioc]; omega⟩
  intro i hi
  by_contra t
  have ne : E.Nonempty := ⟨i, mem_sdiff.mpr ⟨mem_Ioc.mpr (by have := mem_Ico.mp hi; omega), t⟩⟩
  let a := E.min' ne
  have ha : a ∈ E := E.min'_mem ne
  have := (small a ha).2.1
  let A := E.image (p-·)
  have c : A.card = E.card := by
    apply card_image_iff.mpr
    intro x hx y hy e
    have := (small x hx).2.1
    have := (small y hy).2.1
    dsimp at e; omega
  have lt : ∀ j ∈ A, j < q - a := by
    intro j hj
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hj
    have : a ≤ x := E.min'_le x hx
    omega
  have sub : insert (r - a) (insert (q - a) A) ⊆ F := by
    intro j hj
    rcases mem_insert.mp hj with rfl|g
    · exact images r (by simp) a ha
    rcases mem_insert.mp g with rfl|g
    · exact images q (by simp) a ha
    obtain ⟨x, hx, rfl⟩ := mem_image.mp g
    exact images p (by simp) x hx
  have d := card_le_card sub
  have w : r - a ∉ insert (q - a) A := by
    intro v
    rcases mem_insert.mp v with e|e
    · omega
    · have := lt _ e; omega
  rw [card_insert_of_notMem w, card_insert_of_notMem (fun h => (lt _ h).false), c] at d
  have j : F.card + (N - 1) = E.card + V.card := excess _ _
  omega

lemma prime_cost (hn : 3 ≤ N) (hh : 0 < H) (hV : Bounded V H) (size : V.card ≤ N)
    {q r : ℕ} (hp : p.Prime) (hq : q.Prime) (hr : r.Prime) (pq : p < q) (qr : q < r)
    (h : 2 * N + H ≤ 2 * p) (u : r < 2 * N) :
    Ico 1 N ⊆ V ∨ 1 / (2 * (N : ℝ) ^ 3) ≤ miss N V := by
  by_cases l : 1 / (2 * (N : ℝ) ^ 3) ≤ miss N V
  · exact Or.inr l
  left
  apply rigid hn hV size hp hq hr pq qr h u
  intro M hm
  simp only [mem_union, mem_Ico, mem_insert, mem_singleton] at hm
  by_contra! e
  exact l (small_cost hn hh (by omega) hV (by omega) (by omega) (Nat.pos_of_ne_zero e))

lemma free_weak (_hn : 3 ≤ N) (l : 0 < M) (u : M ≤ N) (f : Free V M) :
    ∀ v ∈ V, 1 / (N : ℝ) ≤ |v * (1 / (M : ℝ)) - round (v * (1 / (M : ℝ)))| := by
  intro v hv
  generalize round (v * (1 / (M : ℝ))) = k
  have ne : (v : ℤ) - k * M ≠ 0 := by
    intro g
    exact f v hv (Int.natCast_dvd_natCast.mp ⟨k, by rw [mul_comm]; exact sub_eq_zero.mp g⟩)
  have e : (1 : ℝ) ≤ |(v : ℝ) - k * M| := by
    exact_mod_cast (show (1 : ℤ) ≤ |(v : ℤ) - k * M| by
      have := abs_pos.mpr ne; omega)
  rw [← mul_div_assoc, mul_one, div_sub' (by positivity : (M : ℝ) ≠ 0), mul_comm (M : ℝ), abs_div, abs_of_pos
    (by positivity : 0 < (M : ℝ))]
  exact div_le_div₀ (abs_nonneg _) e (by positivity) (by exact_mod_cast u)

lemma lonely (hn : 3 ≤ N) (hV : Bounded V H) (size : V.card < N)
    (hp : p.Prime) (h : 2 * N + H < 2 * p) (r : p < 2 * N) :
    ∃ b M : ℕ, 0 < M ∧ (M ≤ N ∨ M = p) ∧ b.Coprime M ∧
      ∀ v ∈ V, 1 / (N : ℝ) ≤ |v * (b / (M : ℝ)) - round (v * (b / (M : ℝ)))| := by
  by_cases g : ∃ M ∈ Ioc 0 N, Free V M
  · obtain ⟨M, t, f⟩ := g
    obtain ⟨l, u⟩ := mem_Ioc.mp t
    exact ⟨1, M, l, Or.inl u, Nat.coprime_one_left _, by simpa using free_weak hn l u f⟩
  by_cases z : K N V p = 0
  · have small : ∀ i ∈ Ioc 0 N \ V, 2 * i ≤ H := by
      intro i hi
      obtain ⟨t, f⟩ := mem_sdiff.mp hi
      by_contra! l
      exact g ⟨i, t, (free_double hV l).mpr f⟩
    have c : (Ioc 0 N \ V).card ≤ (V \ Ioc 0 N).card := by
      apply card_le_card_of_injOn (p-·)
      · intro i hi
        have w := small i hi
        obtain ⟨t, f⟩ := mem_sdiff.mp hi
        exact mem_sdiff.mpr ⟨reflected hn hV hp h.le r z (mem_Ioc.mp t).1 w f,
          by rw [mem_Ioc]; dsimp; omega⟩
      · intro i hi j hj e
        have := small i hi
        have := small j hj
        dsimp at e
        omega
    have := excess V N
    omega
  · obtain ⟨b, t⟩ := card_pos.mp (Nat.pos_of_ne_zero z)
    obtain ⟨u, c⟩ := mem_filter.mp t
    exact ⟨b, p, hp.pos, Or.inr rfl, (units_mem.mp u).2, fun v hv => (c v hv _).le⟩
