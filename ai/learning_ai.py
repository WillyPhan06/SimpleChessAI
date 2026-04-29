
"""
learning_ai.py
----------------
Implements a simple value-based learning AI for SimpleChessAI.
Knowledge is stored persistently in data/ai_knowledge.json.
"""

import random
import os
import json

class LearningAI:

    def __init__(self, knowledge_path="data/ai_knowledge.json"):
        """
        Initializes the Learning AI with a value table.
        Loads from file if available.
        Args:
            knowledge_path (str): Path to the persistent knowledge file.
        """
        self.knowledge_path = knowledge_path
        self.value_table = {}
        self._load_knowledge()

    def _load_knowledge(self):
        """
        Loads the value_table from the persistent knowledge file if it exists.
        Initializes an empty table if not found or on error.
        """
        if os.path.exists(self.knowledge_path):
            try:
                with open(self.knowledge_path, "r") as f:
                    raw = json.load(f)
                # Convert keys back to tuples
                self.value_table = {eval(k): v for k, v in raw.items()}
            except Exception:
                self.value_table = {}
        else:
            self.value_table = {}

    def _save_knowledge(self):
        """
        Saves the value_table to the persistent knowledge file.
        """
        try:
            # Convert tuple keys to strings for JSON
            raw = {str(k): v for k, v in self.value_table.items()}
            os.makedirs(os.path.dirname(self.knowledge_path), exist_ok=True)
            with open(self.knowledge_path, "w") as f:
                json.dump(raw, f)
        except Exception:
            pass

    def choose_move(self, game_state):
        """
        Chooses a move based on the learned values.
        Args:
            game_state (GameState): The current game state.
        Returns:
            tuple: The chosen move ((start_row, start_col), (end_row, end_col)).
        """
        """
        Chooses a move based on the learned values.

        Args:
            game_state (GameState): The current game state.

        Returns:
            tuple: The chosen move ((start_row, start_col), (end_row, end_col)).
        """
        legal_moves = game_state.get_legal_moves()
        if not legal_moves:
            return None

        # Evaluate each move based on the value table
        move_values = []
        for move in legal_moves:
            state_move_pair = (self._serialize_state(game_state), move)
            move_values.append((move, self.value_table.get(state_move_pair, 0)))

        # Choose the move with the highest value, break ties randomly
        best_value = max(move_values, key=lambda x: x[1])[1]
        best_moves = [move for move, value in move_values if value == best_value]
        return random.choice(best_moves)

    def update_values(self, game_history, winner):
        """
        Updates the value table based on the game outcome and saves to file.
        Args:
            game_history (list): A list of (state, move) pairs representing the game.
            winner (str): The winner of the game ('A', 'B', or 'draw').
        """
        """
        Updates the value table based on the game outcome and saves to file.

        Args:
            game_history (list): A list of (state, move) pairs representing the game.
            winner (str): The winner of the game ('A', 'B', or 'draw').
        """
        reward = 1 if winner == 'A' else -1 if winner == 'B' else 0
        for state, move in reversed(game_history):
            state_move_pair = (state, move)
            current_value = self.value_table.get(state_move_pair, 0)
            self.value_table[state_move_pair] = current_value + 0.1 * (reward - current_value)
            reward *= 0.9  # Discount factor
        self._save_knowledge()

    def _serialize_state(self, game_state):
        """
        Serializes the game state into a hashable format.
        Args:
            game_state (GameState): The game state to serialize.
        Returns:
            tuple: A hashable representation of the game state.
        """
        """
        Serializes the game state into a hashable format.

        Args:
            game_state (GameState): The game state to serialize.

        Returns:
            tuple: A hashable representation of the game state.
        """
        return tuple(tuple(row) for row in game_state.board)