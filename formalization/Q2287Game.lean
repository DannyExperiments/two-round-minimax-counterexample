import Std
namespace TwoRounds
/-- Rows record Alice's two-move count. A column records Bob's count or his whole word.
The bits of a single mask label distinct terminal outcomes. -/
def bobWins (word : Bool) (mask : Nat) : Bool :=
  let cols := if word then 4 else 3
  let cell (row col : Nat) := mask.testBit (row * cols + col)
  ([0, 1] : List Nat).all fun a₁ =>
    ([0, 1] : List Nat).any fun b₁ =>
      ([0, 1] : List Nat).all fun a₂ =>
        ([0, 1] : List Nat).any fun b₂ =>
          cell (a₁ + a₂) ((if word then 2 * b₁ else b₁) + b₂)

/-- At p = 1/1000 each zero has weight 999 and each one weight 1.
Branch on each of n labeled cells once. Both games are normalized by 1000^n. -/
def winningWeight (word : Bool) : Nat → Nat → Nat
  | 0, mask => if bobWins word mask then 1 else 0
  | n+1, mask => 999 * winningWeight word n mask + winningWeight word n (mask + 2^n)

/-- The same Bernoulli tree, summing the mass of every terminal event. -/
def totalWeight : Nat → Nat
  | 0 => 1
  | n+1 => 999 * totalWeight n + totalWeight n

theorem normalize (n : Nat) : totalWeight n = 1000^n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [totalWeight, ih, Nat.pow_succ]
    omega

set_option maxRecDepth 16000
set_option maxHeartbeats 8000000
theorem strict_reversal : winningWeight false 9 0 * 1000^3 > winningWeight true 12 0 := by
  decide +kernel
#print axioms strict_reversal
end TwoRounds
