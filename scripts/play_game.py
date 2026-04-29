from game.game_state import GameState

def play_game():
    """
    Allows two humans to play the game.
    """
    game = GameState()

    while not game.is_game_over():
        print("\nCurrent Board:")
        print(game)
        print(f"Player {game.current_player}'s turn")

        move = input("Enter your move (e.g., '3,0 to 2,0'): ")
        try:
            start, end = move.split(' to ')
            start = tuple(map(int, start.split(',')))
            end = tuple(map(int, end.split(',')))
            game.apply_move(start, end)
        except Exception as e:
            print(f"Invalid move: {e}")

    print("\nGame Over!")
    print(f"Winner: {game.get_winner()}")

if __name__ == "__main__":
    play_game()