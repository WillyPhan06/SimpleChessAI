def generate_legal_moves(board, current_player):
    """
    Generates all legal moves for the current player.

    Args:
        board (list): The current board state as a 2D list.
        current_player (str): The current player ('A' or 'B').

    Returns:
        list: A list of legal moves, where each move is a tuple ((start_row, start_col), (end_row, end_col)).
    """
    legal_moves = []
    directions = {
        'A': [(-1, 0), (0, -1), (0, 1)],  # Up, Left, Right
        'B': [(1, 0), (0, -1), (0, 1)]   # Down, Left, Right
    }

    for row in range(len(board)):
        for col in range(len(board[row])):
            if board[row][col] == current_player:
                for dr, dc in directions[current_player]:
                    new_row, new_col = row + dr, col + dc

                    # Check if the move is within bounds
                    if 0 <= new_row < len(board) and 0 <= new_col < len(board[0]):
                        # Check if the destination is not occupied by the current player's piece
                        if board[new_row][new_col] == '.' or board[new_row][new_col] != current_player:
                            legal_moves.append(((row, col), (new_row, new_col)))

    return legal_moves