# 第 14 週習題：用 Lean 4 重做 Lambda Calculus 專案

**姓名：** 葉俊成  
**學號：** 111210544  

## AI 使用聲明
本專案之 Lean 4 程式碼（`LambdaCalc/Core.lean`）、Lake 建置設定與說明文件（`README.md`）皆使用 **Gemini AI** 協助設計架構與撰寫初稿，並由本人對照課程先前的 Lambda Calculus 概念與 Lean 4 語法進行確認與整理。

---

## 一、專案動機與目標
延續第 6 週與第 12 週的 Lambda Calculus 主題，本專案改用 **Lean 4** 透過代數資料型別（`inductive`）與模式比對（Pattern Matching）重新實作一個無型別 $\lambda$-演算解譯器，並結合 Lean 的定理證明能力驗證基本歸約性質。

### 實作功能
1. **AST 定義 (`Term`)**：包含變數 `var`、函數抽象 `lam` 與函數應用 `app`。
2. **自由變數計算 (`freeVars`)**：遞迴收集未被綁定的變數名稱。
3. **防捕捉代換 (`subst`)**：在替換前檢查是否會發生變數捕捉，必要時以 `freshVar` 進行 **$\alpha$-轉換**。
4. **單步 $\beta$-歸約 (`step`)**：採用**正規序（Normal Order / 最左最外優先）**策略。
5. **多步追蹤求值 (`evalTrace`)**：加入 `fuel` 步數上限，避免遇到非終止運算式（如 $\Omega$ 組合子）時卡死，並完整輸出每一步化簡軌跡。
6. **Church 編碼範例與定理驗證**：內建 `I`、`TRUE`、`FALSE`、`NOT`、`ZERO`、`ONE`、`SUCC`，並證明基本定理 `step_identity_var` 與 `var_is_normal`。

---

## 二、檔案結構

```text
homework_14/
├── LambdaCalc/
│   └── Core.lean
├── LambdaCalc.lean
├── README.md
├── lake-manifest.json
├── lakefile.toml
└── lean-toolchain
