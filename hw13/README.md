# Lean 4 證明練習｜我如何證明 `P ∧ Q ↔ Q ∧ P`

**姓名：** 葉俊成  
**學號：** 111210544  

## AI 使用聲明
本份說明文件與 Lean 4 證明範例透過 **Gemini AI** 協助整理結構、解讀 Infoview 目標變化與潤飾文字，並由本人對照 Lean 4 語法與邏輯推導規則確認內容。

---

這次我改用 **Infoview 的目標格式**來讀證明：看到 `↔` 就先拆成兩個方向；看到 `→` 就把左邊前提當作函數輸入；看到 `∧` 就照目標要求的順序交出兩份證據。這樣拆解之後，就能清楚理解為什麼同樣一行 `constructor`，在不同層級會產生不同的子目標。

## 一、這個定理證明了什麼？

本題選擇命題邏輯中的**合取交換律（Commutativity of Conjunction）**。對任意兩個命題 `P` 與 `Q` 來說，「`P` 且 `Q`」和「`Q` 且 `P`」在邏輯上完全等價——兩者所需的證據內容相同，只是擺放順序相反。

因為符號 `↔` 代表「若且唯若」，證明時必須分別完成兩個方向：

| 方向 | 假設手上有（前提） | 必須交出的證明（目標） |
| :--- | :--- | :--- |
| 正向 | `h : P ∧ Q` | `Q ∧ P` |
| 反向 | `h : Q ∧ P` | `P ∧ Q` |

宣告 `(P Q : Prop)` 代表 `P`、`Q` 是任意命題，本身不包含任何證據。兩個方向都可以把局部假設命名為 `h`，因為它們各自只在自己的分支內生效。

## 二、Lean 4 證明程式（Tactic 模式）

```lean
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
