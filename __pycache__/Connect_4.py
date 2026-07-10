board = []
turn_counter = 0
import random
from colored import fore, back, style
color: str = f"{fore('red')}"
color2: str = f"{fore('yellow')}"
color3: str = f"{fore('blue')}"
human = f'{color} o {color3}'
computer = f'{color2} o {color3}'
game = True
fall = [5,5,5,5,5,5,5]
for x in range(6):
    row = ["   ","   ","   ","   ","   ","   ","   "]
    board.append(row)
while game:
    print(color3+'-----------------------------')
    for y in range(0,6):
        print("|", end="")
        for x in range(0,7):
            print(board[y][x],end = "|")
        print(" ")
        print("-----------------------------")
    print(style('reset'))
    player_collum = int(input("Pick the row that you want to place your peice in: "))
    board[fall[player_collum]][player_collum] = human
    fall[player_collum] -= 1
    computer_collum = random.randint(0,5)
    while fall[computer_collum] == 0:
        computer_collum = random.randint(0,5)
    board[fall[computer_collum]][computer_collum] = computer
    fall[computer_collum] -= 1
    for y in range(0,6):
        for x in range (0,4):
            if (board[y][x] == human and board[y][x + 1] == human and board[y][x + 2] == human and board[y][x + 3] == human) or (board[y][x] == computer and board[y][x + 1] == computer and board[y][x + 2] == computer and board[y][x + 3] == computer):
                print(board[y][x],style('reset'),"wins!")
                print(color3,"-----------------------------")
                for y in range(0,6):
                    print("|", end="")
                    for x in range(0,7):
                        print(board[y][x],end = "|")
                    print(" ")
                    print("-----------------------------")
                game = False
                break
    for x in range(0,7):
        for y in range(0,3):
            if (board[y][x] == human and board[y + 1][x] == human and board[y + 2][x] == human and board[y + 3][x] == human) or (board[y][x] == computer and board[y + 1][x] == computer and board[y + 2][x] == computer and board[y + 3][x] == computer):
                print(board[y][x],style('reset'),"wins!")
                print(color3,"-----------------------------")
                for y in range(0,6):
                    print("|", end="")
                    for x in range(0,7):
                        print(board[y][x],end = "|")
                    print(" ")
                    print("-----------------------------")
                game = False
                break
    for y in range(0,3):
        for x in range(0,4):
            if (board[y][x] == human and board[y + 1][x + 1] == human and board[y + 2][x + 2] == human and board[y + 3][x + 3] == human) or (board[y][x] == computer and board[y + 1][x + 1] == computer and board[y + 2][x + 2] == computer and board[y + 3][x + 3] == computer):
                print(board[y][x],style('reset'),"wins!")
                print(color3,"-----------------------------")
                for y in range(0,6):
                    print("|", end="")
                    for x in range(0,7):
                        print(board[y][x],end = "|")
                    print(" ")
                    print("-----------------------------")
                game = False
                break
    for y in range(3,6):
        for x in range(0,4):
            if (board[y][x] == human and board[y - 1][x + 1] == human and board[y - 2][x + 2] == human and board[y - 3][x + 3] == human) or (board[y][x] == computer and board[y - 1][x + 1] == computer and board[y - 2][x + 2] == computer and board[y - 3][x + 3] == computer):
                print(board[y][x],style('reset'),"wins!")
                print(color3,"-----------------------------")
                for y in range(0,6):
                    print("|", end="")
                    for x in range(0,7):
                        print(board[y][x],end = "|")
                    print(" ")
                    print("-----------------------------")
                game = False
                break