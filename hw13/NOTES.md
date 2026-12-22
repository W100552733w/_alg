# NOTES｜專案範圍、建置結果與錯誤驗證

**姓名：** 葉俊成  
**學號：** 111210544  

## 1. 專案範圍
本專案示範命題邏輯中「合取交換律」`P ∧ Q ↔ Q ∧ P` 在 Lean 4 中的三種證明寫法：
1. `and_comm_demo`：使用 Tactic 模式逐步拆解目標（`constructor`、`intro`、`exact`）。
2. `and_comm_demo_term`：直接撰寫證明項（`Iff.intro` 與 `And.intro`）。
3. `swap_and_evidence` 與 `and_comm_from_swap`：抽取共用引理，減少重複步驟。

## 2. 建置與檢查方式
```sh
lean --version
lake build
lake env lean Proofs/AndComm.lean
