# Name: Piyush Kumar, ERP: 10965

# Experiment 23: Tic-Tac-Toe Using Min-Max Algorithm

board = [" "] * 9
def display():
    for i in range(0, 9, 3):
        print("|".join(board[i:i+3]))
        if i < 6:
            print("------")

def check_winner():
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    return None

def minimax(is_max):
    winner = check_winner()
    if winner == "X":
        return 1
    if winner == "O":
        return -1
    if " " not in board:
        return 0
    if is_max:
        best = -float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(False)
                board[i] = " "
                best = max(best, score)
        return best
    else:
        best = float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(True)
                board[i] = " "
                best = min(best, score)
        return best

def best_move():
    best_score = -float("inf")
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            score = minimax(False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move

# Main game
print("Tic-Tac-Toe: You are O, Computer is X")
display()
while True:
    # Player's turn
    pos = int(input("Enter position (1-9): ")) - 1
    if pos < 0 or pos > 8 or board[pos] != " ":
        print("Invalid position! Try again.")
        continue
    board[pos] = "O"
    if check_winner() == "O":
        display()
        print("You win!")
        break
    if " " not in board:
        display()
        print("Match Draw!")
        break

    # Computer's turn
    move = best_move()
    board[move] = "X"
    print("\nComputer's move:")
    display()
    if check_winner() == "X":
        print("Computer wins!")
        break
    if " " not in board:
        print("Match Draw!")
        break
