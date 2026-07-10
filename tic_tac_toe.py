board = []
turn_counter = 0
import random
game = True
for x in range(3):
    row = [" "," "," "]
    board.append(row)
while game:
    print(board[0][0],"|",board[0][1],"|",board[0][2])
    print("---------")
    print(board[1][0],"|",board[1][1],"|",board[1][2])
    print("---------")
    print(board[2][0],"|",board[2][1],"|",board[2][2])
    player_row = int(input("Pick the row of the peice: "))
    player_collum = int(input("Pick the collum of the peice: "))
    board[player_row][player_collum] = "x"
    if (board[0][0] == "x" and board[0][1] == "x" and board[0][2] == "x") or (board[0][0] == "o" and board[0][1] == "o" and board[0][2] == "o"):
        print(board[0][0],"wins!")
        break
    elif (board[1][0] == "x" and board[1][1] == "x" and board[1][2] == "x") or (board[1][0] == "o" and board[1][1] == "o" and board[1][2] == "o"):
        print(board[1][0],"wins!")
        break
    elif (board[2][0] == "x" and board[2][1] == "x" and board[2][2] == "x") or (board[2][0] == "o" and board[2][1] == "o" and board[2][2] == "o"):
        print(board[2][0],"wins!")
        break
    elif (board[0][0] == "x" and board[1][0] == "x" and board[2][0] == "x") or (board[0][0] == "o" and board[1][0] == "o" and board[2][0] == "o"):
        print(board[0][0],"wins!")
        break
    elif (board[0][1] == "x" and board[1][1] == "x" and board[2][1] == "x") or (board[0][1] == "o" and board[1][1] == "o" and board[2][1] == "o"):
        print(board[0][1],"wins!")
        break
    elif (board[0][2] == "x" and board[1][2] == "x" and board[2][2] == "x") or (board[0][2] == "o" and board[1][2] == "o" and board[2][2] == "o"):
        print(board[0][2],"wins!")
        break
    elif (board[0][0] == "x" and board[1][1] == "x" and board[2][2] == "x") or (board[0][0] == "o" and board[1][1] == "o" and board[2][2] == "o"):
        print(board[0][0],"wins!")
        break
    elif (board[0][2] == "x" and board[1][1] == "x" and board[2][0] == "x") or (board[0][2] == "o" and board[1][1] == "o" and board[0][2] == "o"):
        print(board[0][2],"wins!")
        break
    turn_counter += 1
    if turn_counter == 9:
        print("It's a tie!")
        break
    computer_row = random.randint(0,2)
    computer_collum = random.randint(0,2)
    while board[computer_row][computer_collum] == "x" or board[computer_row][computer_collum] == "o":
        computer_row = random.randint(0,2)
        coputer_collum = random.randint(0,2)
    board[computer_row][computer_collum] = "o"
    if (board[0][0] == "x" and board[0][1] == "x" and board[0][2] == "x") or (board[0][0] == "o" and board[0][1] == "o" and board[0][2] == "o"):
        print(board[0][0],"wins!")
        break
    elif (board[1][0] == "x" and board[1][1] == "x" and board[1][2] == "x") or (board[1][0] == "o" and board[1][1] == "o" and board[1][2] == "o"):
        print(board[1][0],"wins!")
        break
    elif (board[2][0] == "x" and board[2][1] == "x" and board[2][2] == "x") or (board[2][0] == "o" and board[2][1] == "o" and board[2][2] == "o"):
        print(board[2][0],"wins!")
        break
    elif (board[0][0] == "x" and board[1][0] == "x" and board[2][0] == "x") or (board[0][0] == "o" and board[1][0] == "o" and board[2][0] == "o"):
        print(board[0][0],"wins!")
        break
    elif (board[0][1] == "x" and board[1][1] == "x" and board[2][1] == "x") or (board[0][1] == "o" and board[1][1] == "o" and board[2][1] == "o"):
        print(board[0][1],"wins!")
        break
    elif (board[0][2] == "x" and board[1][2] == "x" and board[2][2] == "x") or (board[0][2] == "o" and board[1][2] == "o" and board[2][2] == "o"):
        print(board[0][2],"wins!")
        break
    elif (board[0][0] == "x" and board[1][1] == "x" and board[2][2] == "x") or (board[0][0] == "o" and board[1][1] == "o" and board[2][2] == "o"):
        print(board[0][0],"wins!")
        break
    elif (board[0][2] == "x" and board[1][1] == "x" and board[2][0] == "x") or (board[0][2] == "o" and board[1][1] == "o" and board[0][2] == "o"):
        print(board[0][2],"wins!")
        break
    turn_counter += 1
    if turn_counter == 9:
        print("It's a tie!")
        break