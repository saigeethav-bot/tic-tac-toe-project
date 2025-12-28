board = ['0','1','2','3','4','5','6','7','8','9']

def display_board():
    print()
    print(f" {board[1]} | {board[2]} | {board[3]}")
    print("---+---+---")
    print(f" {board[4]} | {board[5]} | {board[6]}")
    print("---+---+---")
    print(f" {board[7]} | {board[8]} | {board[9]}")
    print()

player = 1
moves = 0
while moves < 9:
    display_board()
    if player == 1:
        mark = 'X'
    else:
        mark = 'O'

    choice = int(input(f"Player {player}, enter a position: "))
    if choice < 1 or choice > 9:
        print("Invalid position! Try again.")
        continue

    if board[choice] == 'X' or board[choice] == 'O':
        print("Position already taken! Try again.")
        continue

    board[choice] = mark
    moves += 1
    player = 2 if player == 1 else 1

display_board()
print("Game Over!")
