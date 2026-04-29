from game.game_state import GameState
from ai.random_ai import random_ai_move
from ai.minimax_ai import minimax
from ai.learning_ai import LearningAI

def simulate_games(num_games=10, ai1_type="random", ai2_type="minimax"):
    """
    Simulates AI vs AI games and logs the results.

    Args:
        num_games (int): The number of games to simulate.
        ai1_type (str): The type of AI for Player A ("random" or "minimax").
        ai2_type (str): The type of AI for Player B ("random" or "minimax").
    """
    results = {"A": 0, "B": 0, "draw": 0}
    learning_ai_A = LearningAI() if ai1_type == "learning" else None
    learning_ai_B = LearningAI() if ai2_type == "learning" else None

    for _ in range(num_games):
        game = GameState()

        game_history_A = []
        game_history_B = []

        while not game.is_game_over():
            if game.current_player == 'A':
                if ai1_type == "random":
                    move = random_ai_move(game)
                elif ai1_type == "minimax":
                    move, _ = minimax(game, depth=2, maximizing_player=True)
                elif ai1_type == "learning":
                    move = learning_ai_A.choose_move(game)
                    # Record state and move for learning
                    game_history_A.append((learning_ai_A._serialize_state(game), move))
            else:
                if ai2_type == "random":
                    move = random_ai_move(game)
                elif ai2_type == "minimax":
                    move, _ = minimax(game, depth=2, maximizing_player=False)
                elif ai2_type == "learning":
                    move = learning_ai_B.choose_move(game)
                    game_history_B.append((learning_ai_B._serialize_state(game), move))

            game.apply_move(*move)

        winner = game.get_winner()
        if winner:
            results[winner] += 1
        else:
            results["draw"] += 1

        # Update learning AI(s) after each game
        if ai1_type == "learning":
            learning_ai_A.update_values(game_history_A, winner)
        if ai2_type == "learning":
            learning_ai_B.update_values(game_history_B, winner)

    print("Simulation Results:")
    print(f"Player A Wins: {results['A']}")
    print(f"Player B Wins: {results['B']}")
    print(f"Draws: {results['draw']}")


if __name__ == "__main__":
    num_games = int(input("Enter the number of games to simulate: "))
    ai1_type = input("Choose AI type for Player A (random/minimax/learning): ")
    ai2_type = input("Choose AI type for Player B (random/minimax/learning): ")
    
    simulate_games(num_games=num_games, ai1_type=ai1_type, ai2_type=ai2_type)