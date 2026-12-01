"""Practical 1: Tic-Tac-Toe game and simple vacuum-cleaner agent."""


def print_board(board):
    print("\n".join(" " + " | ".join(board[i:i + 3]) + ("\n-----------" if i < 6 else "") for i in (0, 3, 6)))


def winner(board):
    lines = ((0, 1, 2), (3, 4, 5), (6, 7, 8),
             (0, 3, 6), (1, 4, 7), (2, 5, 8),
             (0, 4, 8), (2, 4, 6))
    for a, b, c in lines:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    return None


def play_tic_tac_toe():
    board = [" "] * 9
    player = "X"
    print("TIC-TAC-TOE (two players)")
    print("Choose a position from 1 to 9:")
    print_board([str(i) for i in range(1, 10)])

    while True:
        try:
            position = int(input(f"Player {player}, position (1-9): ")) - 1
        except ValueError:
            print("Enter a number from 1 to 9.")
            continue
        if position not in range(9) or board[position] != " ":
            print("Invalid or occupied position. Try again.")
            continue
        board[position] = player
        print_board(board)
        if winner(board):
            print(f"Player {player} wins!")
            return
        if " " not in board:
            print("Match is a draw.")
            return
        player = "O" if player == "X" else "X"


def vacuum_cleaner_agent():
    rooms = {"A": "Dirty", "B": "Dirty"}
    location = "A"
    print("VACUUM CLEANER AGENT")
    while "Dirty" in rooms.values():
        if rooms[location] == "Dirty":
            print(f"Location {location}: SUCK")
            rooms[location] = "Clean"
        else:
            location = "B" if location == "A" else "A"
            print(f"Move to location {location}")
    print("All rooms are clean.")
    print("Final state:", rooms)


def main():
    print("1. Tic-Tac-Toe Game")
    print("2. Vacuum Cleaner Agent")
    choice = input("Select program (1/2): ").strip()
    if choice == "1":
        play_tic_tac_toe()
    elif choice == "2":
        vacuum_cleaner_agent()
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
