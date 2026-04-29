# 🏗️ Codebase Architecture for SimpleChessAI

This document outlines the architecture for the SimpleChessAI project, focusing on simplicity, interpretability, and educational clarity. The goal is to deeply understand AI concepts through a minimalistic implementation of a deterministic board game and simple AI systems.

---

## 1. Project Structure

The project will be organized as follows:

```
SimpleChessAI/
├── game/                # Core game logic
│   ├── game_state.py    # Game state management
│   ├── move_generator.py # Legal move generation
│   ├── rules.py         # Game rules enforcement
│   └── __init__.py      # Package initialization
├── ai/                  # Simple AI implementations
│   ├── random_ai.py     # Baseline random move generator
│   ├── minimax_ai.py    # Minimax algorithm for optimal play
│   ├── learning_ai.py   # Simple value-based learning AI
│   └── __init__.py      # Package initialization
├── scripts/             # Helper scripts
│   ├── play_game.py     # Script to play the game (human vs human)
│   ├── play_vs_ai.py    # Script to play against AI
│   ├── simulate_games.py # Script to simulate AI vs AI games
├── tests/               # Unit and integration tests
│   ├── test_game.py     # Tests for game logic
│   ├── test_ai.py       # Tests for AI components
│   └── __init__.py      # Package initialization
├── data/                # Data storage (optional)
│   ├── games/           # Recorded games for learning
│   └── logs/            # Logs for simulations
├── rule.md              # Game rules specification
├── architecture.md      # Codebase architecture (this file)
├── README.md            # Project overview and instructions
└── requirements.txt     # Python dependencies
```

---

## 2. Core Components

### 2.1 Game Logic (`game/`)

The `game` module is the foundation of the project, implementing the chess game rules and mechanics as described in `rule.md`. Key components include:

- **Game State Management (`game_state.py`)**:
  - Single source of truth for the game state.
  - Tracks the board, current player, counters, and history.
  - Provides methods to apply moves and check game termination conditions.

- **Move Generation (`move_generator.py`)**:
  - Generates all legal moves for the current player.
  - Ensures moves comply with game rules (e.g., no diagonal moves, no moving onto own pieces).

- **Game Rules (`rules.py`)**:
  - Enforces game rules, including:
    - Win/loss conditions.
    - No-capture counter (20-move limit).
    - Repetition rule (3 identical states).
  - Provides methods to validate moves and update counters.

### 2.2 AI Module (`ai/`)

The `ai` module provides simple, interpretable AI systems. Key components include:

- **Random AI (`random_ai.py`)**:
  - Baseline AI that selects moves randomly.
  - Useful for testing and benchmarking.

- **Minimax AI (`minimax_ai.py`)**:
  - Implements the Minimax algorithm for deterministic optimal play.
  - Optional: Add alpha-beta pruning for efficiency.

- **Learning AI (`learning_ai.py`)**:
  - Simple value-based learning system (Q-learning style).
  - Stores (state, move) → value mappings.
  - Updates values based on win/loss outcomes.
  - Chooses moves based on learned values.
  - **Persistent Knowledge**:
    - The `value_table` is saved to a file (e.g., `data/ai_knowledge.json`) after each game.
    - On initialization, the AI loads the `value_table` from the file if it exists.
    - This ensures the AI retains knowledge across sessions.

### 2.3 Scripts (`scripts/`)

The `scripts` directory contains entry points for interacting with the game and AI:

- **Play Game (`play_game.py`)**:
  - Allows two humans to play the game.

- **Play vs AI (`play_vs_ai.py`)**:
  - Allows a human to play against an AI.

- **Simulate Games (`simulate_games.py`)**:
  - Simulates AI vs AI games for testing and learning.

---

## 3. Design Philosophy

This project prioritizes:

- **Clarity**:
  - Code should be easy to read and understand.

- **Interpretability**:
  - AI decisions should be explainable.

- **Educational Value**:
  - Focus on understanding AI concepts, not building black-box systems.

The project avoids:

- Overengineering or unnecessary complexity.
- Heavy dependencies (e.g., deep learning frameworks).

### Learning Progression

1. **Deterministic Search**:
   - Implement and understand Minimax.

2. **Simple Learning**:
   - Build a value-based learning system (Q-learning style).

3. **Future Extensions**:
   - Add neural networks or advanced techniques only after mastering the basics.

---

## 4. Dependencies

- **Python Version**: 3.9+
- **Libraries**:
  - `numpy`: Numerical computations
  - `pytest`: Testing framework

---

## 5. Future Extensions

While the current focus is on simplicity and learning, future enhancements may include:

- Neural network-based AI (e.g., using PyTorch).
- Support for larger board sizes (e.g., 4 × 4).
- Web-based interface for playing the game.

---

This architecture provides a minimal, learning-focused foundation for implementing the SimpleChessAI project. Each module is designed to be simple, interpretable, and extensible.