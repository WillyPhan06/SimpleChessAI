# 🧩 Game Rules Specification (Final)

## 1. Board

* The game is played on a **3 × 4 grid**:

  * **3 columns** (left → right)
  * **4 rows** (Player B side → Player A side)

* Coordinates (recommended indexing):

```text
(row, col)

Row 0 → Player B back row  
Row 3 → Player A back row  
Col 0 = left, Col 2 = right
```

---

## 2. Players

* Two players:

  * **Player A** (goes first, typically human)
  * **Player B** (second, typically AI)

---

## 3. Initial Setup

* Each player has **3 pieces**

* Starting positions:

```text
Row 0: [ B ][ B ][ B ]
Row 1: [ . ][ . ][ . ]
Row 2: [ . ][ . ][ . ]
Row 3: [ A ][ A ][ A ]
```

* No randomness — setup is always fixed

---

## 4. Turn Order

* Players alternate turns
* **Player A always moves first**

---

## 5. Movement Rules

On a player’s turn:

* They must move **exactly one piece**

A piece can move:

* **Up**: (row - 1, col)
* **Down**: (row + 1, col)
* **Left**: (row, col - 1)
* **Right**: (row, col + 1)

Restrictions:

* Cannot move outside the board
* Cannot move onto a square occupied by your own piece
* Movement is exactly **1 square only**
* **Diagonal movement is not allowed**

---

## 6. Capture Rules

* If a piece moves onto a square occupied by an opponent’s piece:
  → That opponent piece is **captured and removed**

* Capture is **optional**, not mandatory

---

## 7. Legal Move Requirement

* If a player has **no legal moves available** on their turn:
  → They **immediately lose**

**Result:**

* That player: **-1**
* Opponent: **+1**

---

## 8. Win Condition

A player wins if:

* They capture **all opponent pieces**

**Result:**

* Winner: **+1**
* Loser: **-1**

---

## 9. No-Capture Counter (Anti-Stall Rule)

* Maintain a counter of **consecutive moves without any capture**

* Each move:

  * If **no capture occurs** → counter += 1
  * If **a capture occurs** → counter resets to 0

### Rule:

* If the counter reaches **20 moves**:
  → The game ends immediately

**Result:**

* Both players receive: **-1.5**

(Note: This counts total moves, not per player)

---

## 10. Repeated Position Rule (Anti-Loop Rule)

* Track all previous board states, including:

  * Exact piece positions
  * Whose turn it is

### Rule:

* If the **same board state (including same player to move)** occurs **3 times**:
  → The player who causes the repetition **immediately loses**

**Result:**

* That player: **-1.5**
* Opponent: **+1**

---

## 11. No Draws

* The game **cannot end in a draw**

All outcomes are:

* Win: **+1**
* Loss: **-1**
* Hard loss (stall or repetition): **-1.5**

---

## 12. Game Termination Priority (important for implementation)

If multiple conditions could trigger, resolve in this order:

1. **Win by capturing all pieces**
2. **Opponent has no legal moves**
3. **Repetition rule triggered**
4. **20-move no-capture rule**

---

## 13. Determinism

* The game contains:

  * No randomness
  * No hidden information

→ It is a **perfect information, deterministic, zero-sum game**

