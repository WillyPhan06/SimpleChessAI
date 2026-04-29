def check_win_condition(board):
    """
    Checks if a player has won the game.

    Args:
        board (list): The current board state as a 2D list.

    Returns:
        str: The winner ('A', 'B', or None if no winner yet).
    """
    # Check if Player A has no pieces left
    if not any('A' in row for row in board):
        return 'B'  # Player B wins

    # Check if Player B has no pieces left
    if not any('B' in row for row in board):
        return 'A'  # Player A wins

    return None  # No winner yet

def update_no_capture_counter(no_capture_counter, capture_occurred):
    """
    Updates the no-capture counter based on whether a capture occurred.

    Args:
        no_capture_counter (int): The current no-capture counter.
        capture_occurred (bool): Whether a capture occurred in the last move.

    Returns:
        int: The updated no-capture counter.
    """
    if capture_occurred:
        return 0  # Reset counter on capture
    return no_capture_counter + 1  # Increment counter if no capture

def check_no_capture_rule(no_capture_counter):
    """
    Checks if the no-capture rule has been violated (20-move limit).

    Args:
        no_capture_counter (int): The current no-capture counter.

    Returns:
        bool: True if the rule is violated, False otherwise.
    """
    return no_capture_counter >= 20

def detect_repetition(history, current_board):
    """
    Detects if the current board state has occurred three times in the game history.

    Args:
        history (list): A list of previous board states.
        current_board (list): The current board state.

    Returns:
        bool: True if the current board state has occurred three times, False otherwise.
    """
    return history.count(current_board) >= 3