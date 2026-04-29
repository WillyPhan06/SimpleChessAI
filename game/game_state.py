class GameState:
    """
    Represents the state of the game, including the board, current player, counters, and history.
    """

    def __init__(self):
        # Initialize a 3 × 4 board with starting positions
        self.board = [
            ['B', 'B', 'B'],  # Row 0: Player B's pieces
            ['.', '.', '.'],  # Row 1: Empty row
            ['.', '.', '.'],  # Row 2: Empty row
            ['A', 'A', 'A']   # Row 3: Player A's pieces
        ]
        self.current_player = 'A'  # Player A always starts
        self.no_capture_counter = 0  # Tracks consecutive moves without a capture
        self.history = []  # Stores previous board states for repetition tracking

    def apply_move(self, start, end):
        """
        Applies a move from the start position to the end position.

        Args:
            start (tuple): Starting position (row, col).
            end (tuple): Ending position (row, col).
        """
        start_row, start_col = start
        end_row, end_col = end

        # Move the piece
        piece = self.board[start_row][start_col]
        self.board[start_row][start_col] = '.'
        self.board[end_row][end_col] = piece

        # Check if a capture occurred
        if self.current_player == 'A' and self.board[end_row][end_col] == 'B':
            self.no_capture_counter = 0  # Reset counter on capture
        elif self.current_player == 'B' and self.board[end_row][end_col] == 'A':
            self.no_capture_counter = 0  # Reset counter on capture
        else:
            self.no_capture_counter += 1  # Increment counter if no capture

        # Update the current player
        self.current_player = 'B' if self.current_player == 'A' else 'A'

        # Save the current board state to history
        self.history.append(self._copy_board())

    def check_game_termination(self):
        """
        Checks if the game has ended due to win/loss conditions.

        Returns:
            str: The result of the game ('A', 'B', 'draw', or None if the game is ongoing).
        """
        # Check if Player A has no pieces left
        if not any('A' in row for row in self.board):
            return 'B'  # Player B wins

        # Check if Player B has no pieces left
        if not any('B' in row for row in self.board):
            return 'A'  # Player A wins

        # Check if no legal moves are available (to be implemented in move generator)
        # Placeholder: Assume legal moves exist

        # Check no-capture counter
        if self.no_capture_counter >= 20:
            return 'draw'

        # Check repetition rule (to be implemented in rules.py)
        # Placeholder: Assume no repetition

        return None  # Game is ongoing

    def is_game_over(self):
        """
        Checks if the game is over based on win conditions or no legal moves.

        Returns:
            bool: True if the game is over, False otherwise.
        """
        if self.no_capture_counter >= 20:
            return True

        if not any('A' in row for row in self.board):
            return True

        if not any('B' in row for row in self.board):
            return True

        legal_moves = self.get_legal_moves()
        return len(legal_moves) == 0

    def get_winner(self):
        """
        Determines the winner of the game.

        Returns:
            str: 'A' if Player A wins, 'B' if Player B wins, or None for a draw.
        """
        if not any('A' in row for row in self.board):
            return 'B'

        if not any('B' in row for row in self.board):
            return 'A'

        if self.no_capture_counter >= 20:
            return None  # Draw

        return None  # Game is not over yet

    def get_legal_moves(self):
        """
        Wrapper for generating legal moves for the current player.

        Returns:
            list: A list of legal moves for the current player.
        """
        from game.move_generator import generate_legal_moves
        return generate_legal_moves(self.board, self.current_player)

    def _copy_board(self):
        """
        Creates a deep copy of the current board state.

        Returns:
            list: A copy of the board.
        """
        return [row[:] for row in self.board]

    def display_board(self):
        """
        Prints the current board state to the console.
        """
        for row in self.board:
            print(' '.join(row))
        print()