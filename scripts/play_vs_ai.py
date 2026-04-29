from game.game_state import GameState
from ai.random_ai import random_ai_move
from ai.minimax_ai import minimax
from ai.learning_ai import LearningAI

def play_vs_ai(ai_type="random"):

    """
    Allows a human to play against an AI.

    Args:
        ai_type (str): The type of AI to play against ("random", "minimax", or "learning").
    """
    game = GameState()
    learning_ai = LearningAI() if ai_type == "learning" else None
    game_history = []

    while not game.is_game_over():
        print("\nCurrent Board:")
        game.display_board()

        if game.current_player == 'A':
            print("Your turn (Player A)")
            move = input("Enter your move (e.g., '3,0 to 2,0'): ")
            try:
                start, end = move.split(' to ')
                start = tuple(map(int, start.split(',')))
                end = tuple(map(int, end.split(',')))
                game.apply_move(start, end)
            except Exception as e:
                print(f"Invalid move: {e}")
        else:
            print("AI's turn (Player B)")
            if ai_type == "random":
                move = random_ai_move(game)
            elif ai_type == "minimax":
                move, _ = minimax(game, depth=2, maximizing_player=False)
            elif ai_type == "learning":
                move = learning_ai.choose_move(game)
                game_history.append((learning_ai._serialize_state(game), move))
            game.apply_move(*move)

    print("\nGame Over!")
    game.display_board()
    print(f"Winner: {game.get_winner()}")

    # Update learning AI knowledge after the game
    if ai_type == "learning":
        winner = game.get_winner()
        learning_ai.update_values(game_history, winner)

if __name__ == "__main__":
    ai_type = input("Choose AI type (random/minimax/learning): ")
    play_vs_ai(ai_type=ai_type)