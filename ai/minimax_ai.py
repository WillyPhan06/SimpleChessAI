from game.move_generator import generate_legal_moves
from game.rules import check_win_condition


def minimax(game_state, depth, maximizing_player):
    """
    Implements the Minimax algorithm to determine the best move.

    Args:
        game_state (GameState): The current game state.
        depth (int): The depth of the search tree.
        maximizing_player (bool): True if the current player is maximizing, False otherwise.

    Returns:
        tuple: The best move and its evaluation score.
    """
    winner = check_win_condition(game_state.board)
    if winner == 'A':
        return None, 10  # High score for Player A
    elif winner == 'B':
        return None, -10  # Low score for Player B
    elif depth == 0:
        return None, evaluate_board(game_state.board)

    legal_moves = generate_legal_moves(game_state.board, game_state.current_player)
    if not legal_moves:
        return None, -10 if maximizing_player else 10  # No moves available

    best_move = None
    if maximizing_player:
        max_eval = float('-inf')
        for move in legal_moves:
            new_state = simulate_move(game_state, move)
            _, eval = minimax(new_state, depth - 1, False)
            if eval > max_eval:
                max_eval = eval
                best_move = move
        return best_move, max_eval
    else:
        min_eval = float('inf')
        for move in legal_moves:
            new_state = simulate_move(game_state, move)
            _, eval = minimax(new_state, depth - 1, True)
            if eval < min_eval:
                min_eval = eval
                best_move = move
        return best_move, min_eval


def evaluate_board(board):
    """
    Evaluates the board state with a simple heuristic.

    Args:
        board (list): The current board state.

    Returns:
        int: The evaluation score of the board.
    """
    score = 0
    for row in board:
        score += row.count('A') - row.count('B')
    return score


def simulate_move(game_state, move):
    """
    Simulates a move and returns the resulting game state.

    Args:
        game_state (GameState): The current game state.
        move (tuple): The move to simulate ((start_row, start_col), (end_row, end_col)).

    Returns:
        GameState: The new game state after the move.
    """
    from copy import deepcopy

    new_state = deepcopy(game_state)
    new_state.apply_move(*move)
    return new_state