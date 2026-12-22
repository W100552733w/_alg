/-! # 合取交換律的三種 Lean 4 寫法 -/

-- 1. Tactic 模式（使用外層與內層 constructor）
theorem and_comm_demo (P Q : Prop) : P ∧ Q ↔ Q ∧ P := by
  constructor
  · intro h
    constructor
    · exact h.right
    · exact h.left
  · intro h
    constructor
    · exact h.right
    · exact h.left

-- 2. 證明項模式（直接構造匿名函數與 Iff.intro / And.intro）
theorem and_comm_demo_term (P Q : Prop) : P ∧ Q ↔ Q ∧ P :=
  Iff.intro
    (fun h : P ∧ Q => And.intro h.right h.left)
    (fun h : Q ∧ P => And.intro h.right h.left)

-- 3. 引理重用寫法（抽出 swap_and_evidence 並在兩個方向呼叫）
theorem swap_and_evidence (A B : Prop) (h : A ∧ B) : B ∧ A := by
  rcases h with ⟨ha, hb⟩
  exact And.intro hb ha

theorem and_comm_from_swap (P Q : Prop) : P ∧ Q ↔ Q ∧ P := by
  constructor
  · exact swap_and_evidence P Q
  · exact swap_and_evidence Q P
