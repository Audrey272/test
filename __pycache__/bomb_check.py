bomb_board = []
import random
number_board = []
bomb = " 💣"
for y in range(8):
    row_createb = []
    row_createn = []
    bomb_board.append(row_createb)
    number_board.append(row_createn)
    for x in range(0,10):
        bomb_board[y].append("   ")
        number_board[y].append("   ")
def board_print(bomb_board):
    for x in range(0,7):
        print("-------------------------------------")
        print("|", end="")
        for y in range(0,9):
            print(bomb_board[x][y],end = "|")
        print(" ")
    print("-------------------------------------")
def bomb_check(x,y):
    bombs = 0
    for i in range(-1,2):
        for j in range(-1,2):
            add1 = y + i
            add2 = x + j
            if add1 != 0 and add2 != 0 and bomb_board[add2][add1] == bomb:
                bombs += 1
    return bombs
def number_check():
    for x in range(0,7):
        for y in range(0,9):
            bomb_count = f" {bomb_check(x,y)} "
            number_board[x][y] = bomb_count
def place_bombs(columm1, row1):
    bomb_budget = 10
    while bomb_budget != 0:
        bomb_columm = random.randint(0,7)
        bomb_row = random.randint(0,9)
        if bomb_board[bomb_columm][bomb_row] != bomb and bomb_columm != columm1 and bomb_row != row1:
            bomb_board[bomb_columm][bomb_row] = bomb
            bomb_budget -= 1
#number_check()
#board_print(number_board)
row1 = 4
columm1 = 2
place_bombs(columm1, row1)
board_print(bomb_board)