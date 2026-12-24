
# Tic-Tac-Toe using Min-Max Algorithm

board = [" "] * 9

# Display the board
def display_board():
    print()
    for i in range(0, 9, 3):
        print(" " + " | ".join(board[i:i+3]))
        if i < 6:
            print("---+---+---")
    print()

# Check winner
def check_winner(b):
    winning_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, c, d in winning_positions:
        if b[a] == b[c] == b[d] != " ":
            return b[a]

    return None

# Check whether board is full
def is_full(b):
    return " " not in b

# Min-Max algorithm
def minimax(b, is_maximizing):
    winner = check_winner(b)

    if winner == "O":
        return 1
    elif winner == "X":
        return -1
    elif is_full(b):
        return 0

    if is_maximizing:
        best_score = -float("inf")

        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(b, False)
                b[i] = " "
                best_score = max(best_score, score)

        return best_score

    else:
        best_score = float("inf")

        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(b, True)
                b[i] = " "
                best_score = min(best_score, score)

        return best_score

# Find best move for computer
def computer_move():
    best_score = -float("inf")
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    if move != -1:
        board[move] = "O"

# Main game
print("TIC-TAC-TOE GAME")
print("You are X and Computer is O")

while True:
    display_board()

    # Human move
    try:
        position = int(input("Enter position (1-9): ")) - 1

        if position < 0 or position > 8 or board[position] != " ":
            print("Invalid position! Try again.")
            continue

        board[position] = "X"

    except ValueError:
        print("Please enter a number from 1 to 9.")
        continue

    if check_winner(board) == "X":
        display_board()
        print("You win!")
        break

    if is_full(board):
        display_board()
        print("Game Draw!")
        break

    # Computer move
    computer_move()
    print("Computer played its move.")

    if check_winner(board) == "O":
        display_board()
        print("Computer wins!")
        break

    if is_full(board):
        display_board()
        print("Game Draw!")
        break
