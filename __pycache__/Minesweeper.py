board = []
for y in range(8):
    row = []
    board.append(row)
    for x in range(10):
        board[y].append("   ")
def board_print(board):
    for x in range(0,8):
        print("-----------------------------------------")
        print("|", end="")
        for y in range(0,10):
            print(board[x][y],end = "|")
        print(" ")
    print("-----------------------------------------")
board_print(board)