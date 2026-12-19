import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Algebra.Order.Floor.Semiring
import Mathlib.RingTheory.AlgebraicIndependent.Defs
import Mathlib.Data.Fin.VecNotation
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Conditional reduction for the square-position problems in Six-Seven.
The digit and SparseTail definitions below follow SixSeven/Defs.lean at
be174b3a86bd6c12a62593e1573d31f9846ae7cc.  Compile this file on its own.
The modular identities and algebraic independence are explicit hypotheses.
-/

noncomputable section
open Filter Topology
open scoped Classical

namespace SixSeven

def digit (b n : ℕ) : ℕ :=
  (⌊(b : ℝ) ^ n * Real.pi⌋₊) % b

def SparseTail (b : ℕ) (E : ℕ → Prop) : Prop :=
  ∃ N : ℕ, ∀ n : ℕ, 1 ≤ n →
    (E n → digit b (N + n) = 6) ∧ (¬ E n → digit b (N + n) = 7)

namespace Square

def wholePart (b n : ℕ) : ℕ := ⌊(b : ℝ) ^ n * Real.pi⌋₊

def ratio (b : ℕ) : ℝ := (b : ℝ)⁻¹

lemma ratio_bounds {b : ℕ} (hb : 2 ≤ b) : 0 < ratio b ∧ ratio b < 1 := by
  have h : (1 : ℝ) < b := by exact_mod_cast (show 1 < b from hb)
  exact ⟨inv_pos.mpr (by linarith), inv_lt_one_of_one_lt₀ h⟩

lemma prefix_step {b : ℕ} (hb : 2 ≤ b) (n : ℕ) :
    (wholePart b (n+1) : ℝ) =
      digit b (n+1) + (b : ℝ) * wholePart b n := by
  have hdiv : wholePart b (n+1) / b = wholePart b n := by
    unfold wholePart
    rw [pow_succ', mul_assoc, Nat.cast_mul_floor_div_cancel (by omega : b ≠ 0)]
  have h := (Nat.mod_add_div (wholePart b (n+1)) b).symm
  rw [hdiv] at h
  change (wholePart b (n+1) : ℝ) =
    ((wholePart b (n+1) % b : ℕ) : ℝ) + (b : ℝ) * wholePart b n
  exact_mod_cast h

lemma digit_partial {b : ℕ} (hb : 2 ≤ b) (N n : ℕ) :
    ∑ i ∈ Finset.range n, (digit b (N + (i+1)) : ℝ) * ratio b ^ (i+1) =
      wholePart b (N+n) * ratio b ^ n - (wholePart b N : ℝ) := by
  have h : (b : ℝ) * ratio b = 1 := mul_inv_cancel₀ (by exact_mod_cast (by omega : b ≠ 0))
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih, ← Nat.add_assoc, prefix_step hb, pow_succ]
    linear_combination -(wholePart b (N+n) : ℝ) * ratio b ^ n * h

theorem digit_hasSum {b : ℕ} (hb : 2 ≤ b) (N : ℕ) :
    HasSum (fun i : ℕ => (digit b (N + (i+1)) : ℝ) * ratio b ^ (i+1))
      ((b : ℝ)^N * Real.pi - wholePart b N) := by
  obtain ⟨ht, ht1⟩ := ratio_bounds hb
  have ht0 := tendsto_pow_atTop_nhds_zero_of_lt_one ht.le ht1
  have h : (b : ℝ) * ratio b = 1 := mul_inv_cancel₀ (by exact_mod_cast (by omega : b ≠ 0))
  rw [hasSum_iff_tendsto_nat_of_nonneg (fun i => by positivity)]
  simp_rw [digit_partial hb]
  apply Tendsto.sub _ tendsto_const_nhds
  have err : Tendsto (fun n : ℕ =>
        ((b : ℝ)^(N+n) * Real.pi - wholePart b (N+n)) * ratio b ^ n)
      atTop (𝓝 0) := by
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds ht0
    · intro n
      exact mul_nonneg (sub_nonneg.mpr (Nat.floor_le
        (mul_nonneg (by positivity) Real.pi_pos.le))) (pow_nonneg ht.le _)
    · intro n
      exact mul_le_of_le_one_left (pow_nonneg ht.le n)
        (sub_le_iff_le_add'.mpr (Nat.lt_floor_add_one _).le)
  have key (n : ℕ) : (b : ℝ)^N * Real.pi - (wholePart b (N+n) : ℝ) * ratio b ^ n =
      ((b : ℝ)^(N+n) * Real.pi - wholePart b (N+n)) * ratio b ^ n := by
    have hp := congrArg (fun x : ℝ => x^n) h
    simp only [mul_pow, one_pow] at hp
    rw [pow_add]
    linear_combination -(b : ℝ)^N * Real.pi * hp
  simp_rw [← key] at err
  simpa using (tendsto_const_nhds (x := (b : ℝ)^N * Real.pi)).sub err

def indicator (i : ℕ) : ℝ := if ∃ m : ℕ, i+1 = m^2 then 1 else 0

def theta (b : ℕ) : ℝ :=
  1 + 2 * ∑' m : ℕ, ratio b ^ ((m+1)^2)

lemma square_hasSum {b : ℕ} (hb : 2 ≤ b) :
    HasSum (fun i : ℕ => indicator i * ratio b ^ (i+1)) ((theta b - 1)/2) := by
  let f (i : ℕ) := indicator i * ratio b ^ (i+1)
  let g (m : ℕ) := (m+1)^2 - 1
  have hpos (m : ℕ) : g m + 1 = (m+1)^2 := Nat.sub_add_cancel (Nat.one_le_iff_ne_zero.mpr (by positivity))
  have hg : Function.Injective g := by
    intro i j h
    have e : (i+1)^2 = (j+1)^2 := by rw [← hpos, ← hpos, h]
    nlinarith
  have hs : ∀ i, i ∉ Set.range g → f i = 0 := by
    intro i hi
    have hn : ¬ ∃ m : ℕ, i+1 = m^2 := by
      rintro ⟨_ | m, hm⟩
      · simp at hm
      · apply hi
        exact ⟨m, by unfold g; omega⟩
    simp [f, indicator, hn]
  have hf : f ∘ g = fun m : ℕ => ratio b ^ ((m+1)^2) := by
    funext m
    have h : ∃ k : ℕ, g m + 1 = k^2 := ⟨m+1, hpos m⟩
    simp only [Function.comp_apply, f, indicator, ite_eq_left h, one_mul]
    rw [hpos]
  obtain ⟨ht, ht1⟩ := ratio_bounds hb
  have sm : Summable f := by
    apply Summable.of_nonneg_of_le _ _ (summable_geometric_of_lt_one ht.le ht1)
    · intro i
      unfold f indicator
      split <;> positivity
    · intro i
      unfold f indicator
      split
      · rw [one_mul, pow_succ]
        exact mul_le_of_le_one_right (pow_nonneg ht.le _) ht1.le
      · simp [pow_nonneg ht.le]
  have a := (hg.hasSum_iff hs).mpr sm.hasSum
  rw [hf] at a
  unfold theta
  rw [a.tsum_eq]
  convert sm.hasSum using 1
  ring

def predict (u v i : ℕ) : ℕ := if ∃ m : ℕ, i+1 = m^2 then v else u

theorem prediction_hasSum {b : ℕ} (hb : 2 ≤ b) (u v : ℕ) :
    HasSum (fun i : ℕ => (predict u v i : ℝ) * ratio b ^ (i+1))
      (u * ratio b * (1 - ratio b)⁻¹ + ((v : ℝ) - u) * ((theta b - 1)/2)) := by
  obtain ⟨ht, ht1⟩ := ratio_bounds hb
  have hg := (hasSum_geometric_of_lt_one ht.le ht1).mul_left ((u : ℝ) * ratio b)
  apply (hg.add ((square_hasSum hb).mul_left ((v : ℝ) - u))).congr_fun
  intro i
  simp only [indicator, predict, pow_succ]
  split <;> ring

/-- An arbitrary finite set of incorrect predictions contributes a rational
    correction. A putative eventually correct rule would put pi on a line. -/
theorem forced_line {b : ℕ} (hb : 2 ≤ b) (u v N M : ℕ)
    (htail : ∀ i : ℕ, M ≤ i → digit b (N + (i+1)) = predict u v i) :
    ∃ A B : ℚ, Real.pi = (A : ℝ) + (B : ℝ) * theta b := by
  let err (i : ℕ) : ℚ :=
    ((digit b (N + (i+1)) : ℚ) - predict u v i) * (b : ℚ)⁻¹ ^ (i+1)
  let z : ℚ := ∑ i ∈ Finset.range M, err i
  let v0 : ℚ := (b : ℚ)⁻¹
  have h : HasSum (fun i : ℕ => (err i : ℝ))
      ((b : ℝ)^N * Real.pi - wholePart b N -
        (u * ratio b * (1 - ratio b)⁻¹ + ((v : ℝ) - u) * ((theta b - 1)/2))) := by
    apply ((digit_hasSum hb N).sub (prediction_hasSum hb u v)).congr_fun
    intro i
    simp only [err, ratio]
    push_cast
    ring
  have hz : HasSum (fun i : ℕ => (err i : ℝ)) (z : ℝ) := by
    have hf : ∀ i ∉ Finset.range M, (err i : ℝ) = 0 := by
      intro i hi
      have hi' := Nat.le_of_not_gt (mt Finset.mem_range.mpr hi)
      simp [err, htail i hi']
    simpa only [z, Rat.cast_sum] using (hasSum_sum_of_ne_finset_zero hf)
  have e := h.unique hz
  refine ⟨(wholePart b N + u * v0 * (1 - v0)⁻¹ + z - ((v : ℚ) - u)/2) / (b : ℚ)^N,
    (((v : ℚ) - u)/2) / (b : ℚ)^N, ?_⟩
  have hpow : (b : ℝ)^N ≠ 0 := pow_ne_zero _ (by exact_mod_cast (by omega : b ≠ 0))
  unfold v0
  push_cast
  unfold ratio at e
  rw [div_mul_eq_mul_div, ← add_div, eq_div_iff hpow]
  linarith

open MvPolynomial

/-- The three standard theta identities after fixing q = b^(-2). -/
def ClassicalIdentities (b : ℕ) (U V : ℝ) : Prop :=
  ∃ x y : ℝ, theta b ^ 4 = x + y ∧ U = x^2 + x*y + y^2 ∧
    2*V = (y-x)*(x+2*y)*(2*x+y)

lemma eliminate {b : ℕ} {U V : ℝ} (h : ClassicalIdentities b U V) :
    4 * V^2 = (4*U - 3*theta b^8)*(3*theta b^8-U)^2 := by
  obtain ⟨x, y, ht, hu, hv⟩ := h
  have ht8 : theta b ^ 8 = (x+y)^2 := by rw [← ht]; ring
  rw [ht8, hu, show 4*V^2 = (2*V)^2 by ring, hv]
  ring

/-- Algebraic independence forbids an affine rational expression for a
    theta constant satisfying the eliminated equation. -/
lemma no_affine_theta {U V t : ℝ}
    (hind : AlgebraicIndependent ℚ ![Real.pi,U,V])
    (he : 4*V^2 = (4*U-3*t^8)*(3*t^8-U)^2)
    (a c : ℚ) (ht : t = (a : ℝ) + (c : ℝ) * Real.pi) : False := by
  let f : MvPolynomial (Fin 3) ℚ := C a + C c * X 0
  let p : MvPolynomial (Fin 3) ℚ :=
    4 * X 2 ^ 2 - (4*X 1-3*f^8)*(3*f^8-X 1)^2
  have hf : aeval ![Real.pi,U,V] f = t := by
    simp [f, ht]
  have hp : aeval ![Real.pi,U,V] p = 0 := by
    simp [p, hf, he]
  have hz := hind.eq_zero_of_aeval_eq_zero p hp
  have e0 := congrArg (eval ![(0 : ℚ),0,0]) hz
  have e1 := congrArg (eval ![(0 : ℚ),0,1]) hz
  norm_num [p, f] at e0 e1
  norm_num [e0] at e1

theorem no_line {b : ℕ} {U V : ℝ}
    (hind : AlgebraicIndependent ℚ ![Real.pi,U,V])
    (hid : ClassicalIdentities b U V)
    (a c : ℚ) (he : Real.pi = (a : ℝ) + (c : ℝ) * theta b) : False := by
  by_cases hc : c = 0
  · subst c
    simp only [Rat.cast_zero, zero_mul, add_zero] at he
    let p : MvPolynomial (Fin 3) ℚ := X 0 - C a
    have hp : aeval ![Real.pi,U,V] p = 0 := by simp [p, he]
    have hz := hind.eq_zero_of_aeval_eq_zero p hp
    have e := congrArg (eval ![(a+1 : ℚ),0,0]) hz
    simp [p] at e
  · apply no_affine_theta hind (eliminate hid) (-a/c) (1/c)
    have hc' : (c : ℝ) ≠ 0 := by exact_mod_cast hc
    push_cast
    field_simp
    linarith

theorem infinitely_many_errors {b : ℕ} (hb : 2 ≤ b) {U V : ℝ}
    (hind : AlgebraicIndependent ℚ ![Real.pi,U,V])
    (hid : ClassicalIdentities b U V) (u v N M : ℕ) :
    ∃ i ≥ M, digit b (N + (i+1)) ≠ predict u v i := by
  by_contra! h
  obtain ⟨a, c, he⟩ := forced_line hb u v N M h
  exact no_line hind hid a c he

end Square

open Square

theorem squares_of_independence {b : ℕ} (hb : 2 ≤ b) {U V : ℝ}
    (hind : AlgebraicIndependent ℚ ![Real.pi,U,V])
    (hid : ClassicalIdentities b U V) :
    ¬ SparseTail b (fun n => ∃ m : ℕ, n = m ^ 2) := by
  rintro ⟨N, tail⟩
  obtain ⟨i, _, hi⟩ := infinitely_many_errors hb hind hid 7 6 N 0
  have h := tail (i+1) (by omega)
  apply hi
  unfold predict
  split
  · exact h.1 ‹_›
  · exact h.2 ‹_›

theorem squares_dec_of_independence {U V : ℝ}
    (hind : AlgebraicIndependent ℚ ![Real.pi,U,V])
    (hid : ClassicalIdentities 10 U V) :
    ¬ SparseTail 10 (fun n => ∃ m : ℕ, n = m ^ 2) :=
  squares_of_independence (by decide) hind hid

theorem squares_hex_of_independence {U V : ℝ}
    (hind : AlgebraicIndependent ℚ ![Real.pi,U,V])
    (hid : ClassicalIdentities 16 U V) :
    ¬ SparseTail 16 (fun n => ∃ m : ℕ, n = m ^ 2) :=
  squares_of_independence (by decide) hind hid

#print axioms Square.infinitely_many_errors
#print axioms squares_dec_of_independence
#print axioms squares_hex_of_independence

end SixSeven
end
