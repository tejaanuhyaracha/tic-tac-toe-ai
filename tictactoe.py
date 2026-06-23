import random

board = [" " for _ in range(9)]

def print_board():
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])

def check_winner(player):
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    return any(all(board[i] == player for i in win) for win in wins)

while True:
    print_board()

    move = int(input("Enter position (0-8): "))

    if board[move] != " ":
        print("Already occupied!")
        continue

    board[move] = "X"

    if check_winner("X"):
        print_board()
        print("You Win!")
        break

    empty = [i for i in range(9) if board[i] == " "]

    if not empty:
        print("Draw!")
        break

    ai_move = random.choice(empty)
    board[ai_move] = "O"

    if check_winner("O"):
        print_board()
        print("AI Wins!")
        break