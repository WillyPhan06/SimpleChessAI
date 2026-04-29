import unittest
from game.game_state import GameState
from ai.random_ai import random_ai_move
from ai.minimax_ai import minimax

class TestAI(unittest.TestCase):

    def test_random_ai_move(self):
        game = GameState()
        move = random_ai_move(game)
        self.assertIn(move, [
            ((3, 0), (2, 0)),
            ((3, 0), (3, 1)),
            ((3, 1), (2, 1)),
            ((3, 1), (3, 0)),
            ((3, 1), (3, 2)),
            ((3, 2), (2, 2)),
            ((3, 2), (3, 1))
        ])

    def test_minimax_ai(self):
        game = GameState()
        move, score = minimax(game, depth=2, maximizing_player=True)
        self.assertIsNotNone(move)
        self.assertIsInstance(score, int)

if __name__ == '__main__':
    unittest.main()