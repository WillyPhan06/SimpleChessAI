# SimpleChessAI

A minimalistic, interpretable chess-like AI project for educational purposes.

## Features
- 3x4 board, simple deterministic rules ([see rule.md](rule.md))
- Modular architecture ([see architecture.md](architecture.md))
- Random, Minimax, and Learning AI
- Persistent AI knowledge (Learning AI retains knowledge across sessions)
- Scripts for human vs human, human vs AI, and AI vs AI play
- Full unit test coverage

## Setup
1. Install Python 3.9+
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Running
- Play human vs human:
  ```
  python -m scripts.play_game
  ```
- Play human vs AI:
  ```
  python -m scripts.play_vs_ai
  ```
- Simulate AI vs AI games (Train and update data/ai_knowledge.json if 'Learning' model is selected):
  ```
  python -m scripts.simulate_games
  ```

## Learning AI Knowledge
- The Learning AI saves its knowledge to `data/ai_knowledge.json` after each game.
- Knowledge is loaded automatically on startup.

## Testing
Run all tests:
```
python -m unittest discover tests
```

## Project Structure
See [architecture.md](architecture.md) for details.
