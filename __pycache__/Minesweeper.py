import random
import os
import time
first_click = True
flag_count = 10
flag = " 🚩"
bomb = " 💣"
game = True
player_board = []
bomb_board = []
number_board = []
for y in range(8):
    columm_createp = []
    columm_createb = []
    columm_createn = []
    player_board.append(columm_createp)
    bomb_board.append(columm_createb)
    number_board.append(columm_createn)
    for x in range(0,10):
        player_board[y].append("   ")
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
def reveal(x, y):
    if player_board[x][y] == flag:
        print("You can't go there. There is already a flag there.")
    elif player_board[x][y] == " 0 " or player_board[x][y] == " 1 " or player_board[x][y] == " 2 " or player_board[x][y] == " 3 " or player_board[x][y] == " 4 " or player_board[x][y] == " 5 " or player_board[x][y] == " 6 " or player_board[x][y] == " 7 " or player_board[x][y] == " 8 ":
        print("You can't go there. You already dug up that space.")
    elif player_board[x][y] == "   ":
        if number_board[x][y] == " 0 ":
            tile_check(x, y)
        else:
            player_board[x][y] = number_board[x][y]
def tile_check(x, y):
    for i in range(-1,2):
        for j in range(-1,2):
            if number_board[i + x][j + y] != " 0 ":
                player_board[i + x][j + y] = number_board[i + x][j + y]
            elif number_board[i + x][j + y] == " 0 " and player_board[i + x][j + y] == "   ":
                x += i
                y += j
                player_board[x][y] = number_board[x][y]
                tile_check(x, y)
def number_check():
    for x in range(0,7):
        for y in range(0,9):
            bomb_count = bomb_check(x, y)
            number_board[x][y] = bomb_count
def bomb_check(x,y):
    if bomb_board[x][y] == bomb:
        return "   "
    bombs = 0
    for i in range(-1,2):
        for j in range(-1,2):
            add1 = y + i
            add2 = x + j
            if add1 > -1 and add2 > -1 and bomb_board[add2][add1] == bomb:
                bombs += 1
    return f" {bombs} "
#Bomb check, number check and place bombs all work fine
def place_bombs(x, y):
    for i in range(0,7):
        for j in range(0,9):
            bomb_board[i][j] = "   "
    bomb_budget = 10
    while bomb_budget != 0:
        bomby = random.randint(0,6)
        bombx = random.randint(0,8)
        if bomb_board[bomby][bombx] != bomb and bomby != y and bombx != x:
            bomb_board[bomby][bombx] = bomb
            bomb_budget -= 1
while game == True:
    if first_click == True:
        board_print(player_board)
        y = int(input("Pick the columm you would like to dig up: "))
        x = int(input("Pick the row you would like to dig up: "))
        place_bombs(x, y)
        number_check()
        reveal(x, y)
        first_click = False
    else:
        os.system("cls")
        board_print(player_board)
        #board_print(bomb_board)
        #board_print(number_board)
        choice = input("Would you like to dig up a square, place a flag or undo a flag placement? ")
        if choice == "dig":
            y = int(input("Pick the columm you would like to dig up: "))
            x = int(input("Pick the row you would like to dig up: "))
            if bomb_board[x][y] == bomb:
                print("You blew up. Game over.")
                board_print(player_board)
                board_print(bomb_board)
                game = False
            reveal(x, y)
        elif choice == "flag":
            y = int(input("Pick the columm you would like to place your flag in: "))
            x = int(input("Pick the row you would like to place your flag in: "))
            if flag_count > 0:
                if player_board[x][y] != "   ":
                    print("You can't flag there. That space has already been revealed")
                else:
                    player_board[x][y] = flag
                    number_board[x][y] = flag
                    flag_count -= 1
            else:
                print("You're out of flags. To get more, remove existing flags")
                time.sleep(2)
        elif choice == "undo flag":
            y = int(input("Pick the columm of the flag you'd like to undo: "))
            x = int(input("Pick the row of the flag you'd like to undo: "))
            player_board[x][y] = "   "
            number_board[x][y] = bomb_check(x, y)
            flag_count += 1
        if number_board == player_board:
            print("You win!")
            game = False