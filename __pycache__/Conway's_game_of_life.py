import os
import random
import time
board = []
simulation = True
for x in range(100):
    row = []
    board.append(row)
    for y in range(300):
        board[x].append(" ")
def board_print(board):
    for y in range(0,100):
        print(" ", end="")
        for x in range(0,300):
            print(board[y][x],end = "")
        print(" ")
#Rules:
#1. Every cell with one or no neighbors dies
#2. Every cell with four or more neighbors dies
#3. Every cell with two or three neighbors survives
#4. If an empty cell has three neighbors it will become populated
def neighbor_check(board,y,x):
    neighbors = 0
    for i in range(-1,2):
        for j in range(-1,2):
            if x + i >= 0 and y + j >= 0 and board[y + j][x + i] == "o" and x + i < len(board[0]) and y + j < len(board):
                if j != 0 or i != 0:
                    neighbors += 1
    return neighbors
def rule_use(board):
    born = []
    die = []
    for y in range(0,99):
        for x in range(0,299):
            if neighbor_check(board,y,x) == 3:
                born.append((y,x))
            elif neighbor_check(board,y,x) < 2:
                die.append((y,x))
            elif neighbor_check(board,y,x) > 3:
                die.append((y,x))
    for y,x in born:
        board[y][x] = "o"
    for y,x in die:
        board[y][x] = " "
for x in range (0,3000):
    board[random.randint(0,99)][random.randint(0,299)] = "o"
while simulation == True:
    board_print(board)
    time.sleep(0.1)
    os.system('cls')
    rule_use(board)