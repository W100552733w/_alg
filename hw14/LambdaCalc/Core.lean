/-! # 第 14 週 Lean 4 專案：無型別 Lambda Calculus 定義與 β-歸約 -/

namespace LambdaCalc

/-- 1. Lambda 項（Term）的歸納定義 -/
inductive Term where
  | var (name : String) : Term
  | lam (param : String) (body : Term) : Term
  | app (fn : Term) (arg : Term) : Term
  deriving Repr, BEq, DecidableEq

/-- 2. 將 Term 轉成易讀字串 -/
def Term.toString : Term → String
  | .var x => x
  | .lam x body => s!"(λ{x}.{body.toString})"
  | .app f a => s!"({f.toString} {a.toString})"

instance : ToString Term := ⟨Term.toString⟩

/-- 3. 自由變數集合（List 去重實作） -/
def freeVars : Term → List String
  | .var x => [x]
  | .lam x body => (freeVars body).filter (· != x)
  | .app f a => freeVars f ++ freeVars a

/-- 4. 取得未出現在給定清單中的新變數名稱（用於 α-轉換避免變數捕捉） -/
def freshVar (base : String) (used : List String) : String :=
  if used.contains base then
    used.foldl (fun acc _ => acc ++ "'") (base ++ "'")
  else
    base

/-- 5. 避免變數捕捉的代換：M [x := N] -/
partial def subst (t : Term) (x : String) (replacement : Term) : Term :=
  match t with
  | .var y => if y == x then replacement else .var y
  | .app f a => .app (subst f x replacement) (subst a x replacement)
  | .lam y body =>
      if y == x then
        .lam y body
      else if (freeVars replacement).contains y then
        let newY := freshVar y (freeVars body ++ freeVars replacement ++ [x])
        let renamed := subst body y (.var newY)
        .lam newY (subst renamed x replacement)
      else
        .lam y (subst body x replacement)

/-- 6. 單步 β-歸約（正規序 Normal Order：最左最外優先） -/
partial def step : Term → Option Term
  | .app (.lam x body) arg => some (subst body x arg)
  | .app f a =>
      match step f with
      | some f' => some (.app f' a)
      | none =>
          match step a with
          | some a' => some (.app f a')
          | none => none
  | .lam x body =>
      match step body with
      | some body' => some (.lam x body')
      | none => none
  | .var _ => none

/-- 7. 多步求值並記錄完整化簡軌跡（加上 fuel 避免非終止程式無窮遞迴） -/
partial def evalTrace (fuel : Nat) (t : Term) : List Term :=
  match fuel with
  | 0 => [t]
  | n + 1 =>
      match step t with
      | none => [t]
      | some t' => t :: evalTrace n t'

-- =============================================================
-- 經典 Church 編碼定義
-- =============================================================
def I : Term := .lam "x" (.var "x")
def TRUE : Term := .lam "t" (.lam "f" (.var "t"))
def FALSE : Term := .lam "t" (.lam "f" (.var "f"))
def NOT : Term := .lam "b" (.app (.app (.var "b") FALSE) TRUE)

def ZERO : Term := .lam "f" (.lam "x" (.var "x"))
def ONE : Term := .lam "f" (.lam "x" (.app (.var "f") (.var "x")))
def SUCC : Term :=
  .lam "n" (.lam "f" (.lam "x"
    (.app (.var "f") (.app (.app (.var "n") (.var "f")) (.var "x")))))

-- =============================================================
-- 形式化驗證定理（Lean Kernel 直接檢查）
-- =============================================================

/-- 定理 1：恆等函數套用到任意變數 a，單步 β-歸約結果必為 a -/
theorem step_identity_var (a : String) :
    step (.app I (.var a)) = some (.var a) := by
  rfl

/-- 定理 2：單一變數已為正規形式，無法再做單步歸約 -/
theorem var_is_normal (x : String) :
    step (.var x) = none := by
  rfl

/-- 執行評估展示 -/
#eval s!"NOT TRUE trace: {evalTrace 10 (.app NOT TRUE)}"
#eval s!"SUCC 0 trace:   {evalTrace 10 (.app SUCC ZERO)}"

end LambdaCalc
