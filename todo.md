# 📝 TODO Plan for SimpleChessAI

This document outlines the detailed steps to implement the SimpleChessAI project, divided into multiple phases for incremental development. Each phase builds upon the previous one, ensuring a structured and manageable workflow.

---

## Phase 1: Core Game Logic

### 1.1 Implement `game_state.py`
- [ ] Define the `GameState` class:
  - [ ] Represent the 3 × 4 board as a 2D list.
  - [ ] Track the current player.
  - [ ] Maintain counters (e.g., no-capture counter).
  - [ ] Store the history of board states for repetition tracking.
- [ ] Add methods to:
  - [ ] Initialize the game state.
  - [ ] Apply moves and update the board.
  - [ ] Check for game termination conditions (win/loss).

### 1.2 Implement `move_generator.py`
- [ ] Define a function to generate all legal moves for the current player.
- [ ] Ensure moves comply with:
  - [ ] Board boundaries.
  - [ ] Movement rules (e.g., no diagonal moves).
  - [ ] Occupancy rules (e.g., no moving onto own pieces).

### 1.3 Implement `rules.py`
- [ ] Define functions to enforce game rules:
  - [ ] Check win/loss conditions.
  - [ ] Update and validate the no-capture counter.
  - [ ] Detect repeated board states.
  - [ ] Implement the no-capture counter rule (20-move limit).
  - [ ] Implement the repetition rule (3 identical states).
- [ ] Integrate these rules with the `GameState` class.

### 1.4 Testing for Core Game Logic
- [ ] Write unit tests for `game_state.py`:
  - [ ] Test board initialization.
  - [ ] Test move application.
  - [ ] Test game termination conditions.
- [ ] Write unit tests for `move_generator.py`:
  - [ ] Test legal move generation.
- [ ] Write unit tests for `rules.py`:
  - [ ] Test win/loss conditions.
  - [ ] Test no-capture counter.
  - [ ] Test repetition detection.

---

## Phase 2: Basic AI Implementation

### 2.1 Implement `random_ai.py`
- [ ] Define a function to select a random legal move.
- [ ] Integrate with the `GameState` class to fetch legal moves.

### 2.2 Implement `minimax_ai.py`
- [ ] Define the Minimax algorithm:
  - [ ] Evaluate board states using a simple heuristic (e.g., piece count).
  - [ ] Implement recursive search for optimal moves.
  - [ ] Add optional alpha-beta pruning for efficiency.
- [ ] Integrate with the `GameState` class to simulate moves.

### 2.3 Testing for Basic AI
- [ ] Write unit tests for `random_ai.py`:
  - [ ] Test random move selection.
- [ ] Write unit tests for `minimax_ai.py`:
  - [ ] Test Minimax decision-making.
  - [ ] Test alpha-beta pruning (if implemented).

---

## Phase 3: Learning AI Implementation

### 3.1 Implement `learning_ai.py`
- [ ] Define a simple value-based learning system:
  - [ ] Use a dictionary to store (state, move) → value mappings.
  - [ ] Initialize values to 0.
  - [ ] Update values based on win/loss outcomes.
- [ ] Add methods to:
  - [ ] Choose moves based on learned values.
  - [ ] Update values after each game.

### 3.2 Simulate Games for Learning
- [ ] Use `simulate_games.py` to:
  - [ ] Simulate AI vs AI games (e.g., Random AI vs Learning AI).
  - [ ] Collect data to improve the learning AI.

### 3.3 Testing for Learning AI
- [ ] Write unit tests for `learning_ai.py`:
  - [ ] Test value initialization.
  - [ ] Test value updates after games.
  - [ ] Test move selection based on values.

---

## Phase 4: Scripts and Integration

### 4.1 Implement `play_game.py`
- [ ] Allow two humans to play the game.
- [ ] Display the board and prompt for moves.

### 4.2 Implement `play_vs_ai.py`
- [ ] Allow a human to play against an AI (Random or Minimax).
- [ ] Display the board and prompt for moves.

### 4.3 Implement `simulate_games.py`
- [ ] Simulate AI vs AI games.
- [ ] Log results for analysis.

### 4.4 Integration Testing
- [ ] Test the full game loop with:
  - [ ] Human vs Human.
  - [ ] Human vs AI.
  - [ ] AI vs AI.

---

## Phase 5: Persistent AI Knowledge

### 5.1 Save AI Knowledge
- [ ] Update `learning_ai.py` to save the `value_table` to a file (e.g., `data/ai_knowledge.json`) after each game.
- [ ] Ensure the file is created if it does not exist.

### 5.2 Load AI Knowledge
- [ ] Update `learning_ai.py` to load the `value_table` from the file during initialization.
- [ ] Handle cases where the file does not exist (initialize an empty `value_table`).

### 5.3 Testing for Persistent AI Knowledge
- [ ] Write unit tests to verify that the `value_table` is correctly saved to and loaded from the file.
- [ ] Test scenarios where the file is missing or corrupted.

---

## Phase 6: Documentation and Cleanup

### 6.1 Documentation
- [ ] Update `README.md`:
  - [ ] Add project overview.
  - [ ] Provide setup instructions.
  - [ ] Explain how to run scripts.
- [ ] Add docstrings to all modules and functions.

### 6.2 Code Cleanup
- [ ] Refactor code for readability and maintainability.
- [ ] Remove unused code and dependencies.

---

This plan provides a clear roadmap for implementing the SimpleChessAI project in manageable phases. Each phase focuses on a specific aspect of the project, ensuring steady progress and a solid foundation for future enhancements.