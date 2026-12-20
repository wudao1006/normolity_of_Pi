import SixSeven.Defs
import DigitSemantics

/-!
Proofs of SixSeven.Ladder's log_gaps_dec and log_gaps_hex.
Use Yu's variable-period bound at ε = 1/4. Import only the definitions
from Six-Seven, not the conjectures in Ladder.
-/

namespace SixSeven

-- Inside this part of a dyadic band, each possible witness m can be tested
-- using the constant multiplier k + 1. The two strict cases exclude m.
private theorem log_gaps_marker_iff (k r : ℕ)
    (lo : 2 ^ k * (k + 1) ≤ r)
    (hi : r + (k + 1) < 2 * (2 ^ k * (k + 1))) :
    (∃ m : ℕ, r = m * (Nat.log 2 (m + 1) + 1)) ↔ (k + 1) ∣ r := by
  change _ ↔ ∃ m : ℕ, r = (k + 1) * m
  refine exists_congr fun m => ?_
  rw [Nat.mul_comm (k + 1) m]
  rcases lt_trichotomy (Nat.log 2 (m + 1)) k with h | h | h
  · have hm : m + 1 ≤ 2 ^ k := (Nat.lt_pow_of_log_lt (by decide : 1 < 2) h).le
    have hp := Nat.mul_le_mul_right (k + 1) hm
    rw [Nat.add_mul m 1, Nat.one_mul] at hp
    have hc : m * (Nat.log 2 (m + 1) + 1) ≤ m * (k + 1) :=
      Nat.mul_le_mul_left m (Nat.succ_le_succ h.le)
    constructor <;> intro he <;> omega
  · rw [h]
  · have hm : 2 ^ (k + 1) ≤ m + 1 :=
      Nat.pow_le_of_le_log (Nat.succ_ne_zero m) h
    have hp := Nat.mul_le_mul_right (k + 1) hm
    rw [Nat.pow_add_one', Nat.mul_assoc, Nat.add_mul m 1, Nat.one_mul] at hp
    have hc : m * (k + 1) ≤ m * (Nat.log 2 (m + 1) + 1) :=
      Nat.mul_le_mul_left m (Nat.succ_le_succ h.le)
    constructor <;> intro he <;> omega

/-- Any digit function satisfying the integer variable-period bound excludes
the logarithmic pattern after every finite prefix. -/
theorem log_gaps_of_variable_period (d : ℕ → ℕ) (threshold : ℕ)
    (hperiod : ∀ n t L : ℕ, threshold ≤ n + t → 0 < t →
      (∀ j : ℕ, j + t < L → d (n + j + 1) = d (n + j + t + 1)) →
      4 * L ≤ n + 9 * t) :
    ¬ ∃ N : ℕ, ∀ n : ℕ, 1 ≤ n →
      ((∃ m : ℕ, n = m * (Nat.log 2 (m + 1) + 1)) → d (N + n) = 6) ∧
      (¬ (∃ m : ℕ, n = m * (Nat.log 2 (m + 1) + 1)) → d (N + n) = 7) := by
  rintro ⟨N, tail⟩
  let k := N + threshold + 6
  let t := k + 1
  let B := 2 ^ k * t
  have hk : k < 2 ^ k := Nat.lt_pow_self (by decide : 1 < 2)
  have ht : 0 < t := Nat.succ_pos k
  have hB : 7 * t ≤ B := Nat.mul_le_mul_right t (show 7 ≤ 2 ^ k by omega)
  have band (r : ℕ) (lo : B ≤ r) (hi : r + t < 2 * B) :
      (t ∣ r → d (N + r) = 6) ∧ (¬ t ∣ r → d (N + r) = 7) := by
    have hr := tail r (by omega)
    rw [log_gaps_marker_iff k r lo hi] at hr
    exact hr
  -- Read the block at relative positions B+1 through 2B-2t, inclusively.
  have periodic : ∀ j : ℕ, j + t < B - 2 * t →
      d (N + B + j + 1) = d (N + B + j + t + 1) := by
    intro j hj
    let r := B + j + 1
    have left := band r (by omega) (by omega)
    have right := band (r + t) (by omega) (by omega)
    rw [Nat.dvd_add_self_right] at right
    rw [show N + B + j + 1 = N + r by omega,
        show N + B + j + t + 1 = N + (r + t) by omega]
    by_cases h : t ∣ r
    · exact (left.1 h).trans (right.1 h).symm
    · exact (left.2 h).trans (right.2 h).symm
  have bound := hperiod (N + B) t (B - 2 * t) (by omega) ht periodic
  omega

-- Mathlib counts from zero; SixSeven counts from one.
private theorem mathlib_digit_val {b : ℕ} [NeZero b] (hb : 2 ≤ b) (k : ℕ) :
    (Real.digits (Int.fract Real.pi) b k).val = digit b (k + 1) := by
  apply Int.natCast_inj.mp
  rw [← PiPower.fractionalDigit_eq_digits Real.pi hb k]
  unfold digit
  rw [Int.natCast_mod, Int.natCast_floor_eq_floor (mul_nonneg (by positivity) Real.pi_pos.le)]
  have hd := PiPower.fractionalDigit_bounds Real.pi hb k
  conv_lhs => rw [← Int.emod_eq_of_lt hd.1 hd.2]
  simp [PiPower.fractionalDigit, Int.sub_emod]

theorem log_gaps {b : ℕ} [NeZero b] (hb : 2 ≤ b) :
    ¬ SparseTail b (fun n => ∃ m : ℕ, n = m * (Nat.log 2 (m + 1) + 1)) := by
  obtain ⟨T, hT⟩ := PiBlocks.pi_variable_period hb (show (0 : ℝ) < 1/4 by norm_num)
  apply log_gaps_of_variable_period (digit b) T
  intro n t L hTn ht heq
  have h := hT n t L ht hTn (fun j hj => by
    apply Fin.ext
    rw [mathlib_digit_val hb, mathlib_digit_val hb]
    exact heq j hj)
  have h' : (4 : ℝ) * L ≤ n + 9 * (t : ℝ) := by linarith
  exact_mod_cast h'

theorem log_gaps_dec :
    ¬ SparseTail 10 (fun n => ∃ m : ℕ, n = m * (Nat.log 2 (m + 1) + 1)) :=
  log_gaps (by decide)

theorem log_gaps_hex :
    ¬ SparseTail 16 (fun n => ∃ m : ℕ, n = m * (Nat.log 2 (m + 1) + 1)) :=
  log_gaps (by decide)

#print axioms log_gaps
#print axioms log_gaps_dec
#print axioms log_gaps_hex
end SixSeven
