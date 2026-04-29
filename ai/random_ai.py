import random
from game.move_generator import generate_legal_moves


def random_ai_move(game_state):
    """
    Selects a random legal move for the current player.

    Args:
        game_state (GameState): The current game state.

    Returns:
        tuple: A randomly selected move ((start_row, start_col), (end_row, end_col)).
    """
    legal_moves = generate_legal_moves(game_state.board, game_state.current_player)
    if not legal_moves:
        return None  # No legal moves available
    return random.choice(legal_moves)