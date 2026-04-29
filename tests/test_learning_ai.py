import unittest
from game.game_state import GameState
from ai.learning_ai import LearningAI

class TestLearningAI(unittest.TestCase):

    def setUp(self):
        self.ai = LearningAI()
        self.game = GameState()

    def test_choose_move(self):
        move = self.ai.choose_move(self.game)
        self.assertIn(move, self.game.get_legal_moves())

    def test_update_values(self):
        game_history = [
            (self.ai._serialize_state(self.game), ((3, 0), (2, 0))),
            (self.ai._serialize_state(self.game), ((2, 0), (1, 0)))
        ]
        self.ai.update_values(game_history, winner='A')
        for state, move in game_history:
            self.assertIn((state, move), self.ai.value_table)
            self.assertGreater(self.ai.value_table[(state, move)], 0)

if __name__ == '__main__':
    unittest.main()