def display_board(board):
    """Prints the current 3x3 game board."""
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def get_valid_move(board, current_player):
    """Prompts the current player for a move and validates input."""
    while True:
        choice = input(f"Player {current_player}, choose a position (1-9): ").strip()

        # Check if input is a valid integer between 1 and 9
        if not choice.isdigit():
            print("Invalid input. Please enter a number between 1 and 9.")
            continue

        position = int(choice)
        if position < 1 or position > 9:
            print("Invalid input. Please enter a number between 1 and 9.")
            continue

        # Convert 1-9 input to 0-8 list index and check if spot is free
        index = position - 1
        if board[index] in ["X", "O"]:
            print("Spot taken, try again")
            continue

        return index


def check_winner(board, player):
    """Checks all 8 winning combinations for the given player."""
    win_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6)              # Diagonals
    ]
    for a, b, c in win_combinations:
        if board[a] == board[b] == board[c] == player:
            return True
    return False


def is_board_full(board):
    """Returns True if all spots on the board are occupied by X or O."""
    return all(spot in ["X", "O"] for spot in board)


def play_game():
    """Runs a single round of Tic-Tac-Toe."""
    board = [str(i) for i in range(1, 10)]
    current_player = "X"

    print("=== Welcome to Tic-Tac-Toe ===")
    print("Player 1 is X | Player 2 is O")
    display_board(board)

    while True:
        move_index = get_valid_move(board, current_player)
        board[move_index] = current_player
        display_board(board)

        if check_winner(board, current_player):
            player_num = "1" if current_player == "X" else "2"
            print(f"Player {player_num} ({current_player}) wins!")
            break

        if is_board_full(board):
            print("It's a draw!")
            break

        # Switch turns
        current_player = "O" if current_player == "X" else "X"


def ask_play_again():
    """Asks the user if they want to play another round."""
    while True:
        answer = input("Do you want to play again? Yes/No: ").strip().lower()
        if answer in ["yes", "y"]:
            return True
        elif answer in ["no", "n"]:
            return False
        else:
            print("Invalid input. Please enter Yes or No.")


def main():
    """Main program loop."""
    while True:
        play_game()
        if not ask_play_again():
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()