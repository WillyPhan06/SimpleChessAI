import unittest
from game.game_state import GameState
from game.move_generator import generate_legal_moves
from game.rules import check_win_condition, update_no_capture_counter, check_no_capture_rule, detect_repetition

class TestGameLogic(unittest.TestCase):

    def test_board_initialization(self):
        game = GameState()
        expected_board = [
            ['B', 'B', 'B'],
            ['.', '.', '.'],
            ['.', '.', '.'],
            ['A', 'A', 'A']
        ]
        self.assertEqual(game.board, expected_board)
        self.assertEqual(game.current_player, 'A')

    def test_apply_move(self):
        game = GameState()
        game.apply_move((3, 0), (2, 0))  # Move Player A's piece up
        self.assertEqual(game.board[3][0], '.')
        self.assertEqual(game.board[2][0], 'A')
        self.assertEqual(game.current_player, 'B')

    def test_generate_legal_moves(self):
        game = GameState()
        legal_moves = generate_legal_moves(game.board, 'A')
        expected_moves = [
            ((3, 0), (2, 0)),
            ((3, 0), (3, 1)),
            ((3, 1), (2, 1)),
            ((3, 1), (3, 0)),
            ((3, 1), (3, 2)),
            ((3, 2), (2, 2)),
            ((3, 2), (3, 1))
        ]
        self.assertCountEqual(legal_moves, expected_moves)

    def test_check_win_condition(self):
        board = [
            ['.', '.', '.'],
            ['.', '.', '.'],
            ['.', '.', '.'],
            ['A', 'A', 'A']
        ]
        self.assertEqual(check_win_condition(board), 'A')

        board = [
            ['B', 'B', 'B'],
            ['.', '.', '.'],
            ['.', '.', '.'],
            ['.', '.', '.']
        ]
        self.assertEqual(check_win_condition(board), 'B')

    def test_no_capture_counter(self):
        self.assertEqual(update_no_capture_counter(0, False), 1)
        self.assertEqual(update_no_capture_counter(5, True), 0)
        self.assertTrue(check_no_capture_rule(20))
        self.assertFalse(check_no_capture_rule(19))

    def test_detect_repetition(self):
        history = [
            [['B', 'B', 'B'], ['.', '.', '.'], ['.', '.', '.'], ['A', 'A', 'A']],
            [['B', 'B', 'B'], ['.', '.', '.'], ['.', '.', '.'], ['A', 'A', 'A']],
            [['B', 'B', 'B'], ['.', '.', '.'], ['.', '.', '.'], ['A', 'A', 'A']]
        ]
        current_board = [['B', 'B', 'B'], ['.', '.', '.'], ['.', '.', '.'], ['A', 'A', 'A']]
        self.assertTrue(detect_repetition(history, current_board))

if __name__ == '__main__':
    unittest.main()