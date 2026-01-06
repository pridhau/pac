import random
import numpy as np



#UNUSED gets the amount of mines the given block is touching
def amt_mines_touching_in_grid(x, y, grid):
    coords_around = [(x-1, y-1), (x, y-1), (x+1, y-1), 
                     (x-1, y),             (x+1, y), 
                     (x-1, y+1), (x, y+1), (x+1, y+1)]
    amt = 0
    for coord in coords_around:
        if 0 <= coord[0] < len(grid) and 0 <= coord[1] < len(grid[0]) and grid[coord[0]][coord[1]] == -1:
            amt += 1
    return amt


#gets the amount of mines the given block is touching
def amt_mines_touching(x, y, mines_lst):
    coords_around = [(x-1, y-1), (x, y-1), (x+1, y-1), 
                     (x-1, y),             (x+1, y), 
                     (x-1, y+1), (x, y+1), (x+1, y+1)]
    amt = 0
    for mine in mines_lst:
        if mine in coords_around:
            amt += 1
    return amt

def generate_unique_random_pairs(num_pairs, upper_bound1, upper_bound2):
    """
    Generates a list of unique pairs of random numbers within a specified range.
    """

    unique_pairs = set()
    while len(unique_pairs) < num_pairs:
        num1 = random.randint(0, upper_bound1)
        num2 = random.randint(0, upper_bound2)
        # Ensure the pair itself is unique (order doesn't matter for uniqueness)
        pair = tuple(sorted((num1, num2)))
        unique_pairs.add(pair)
    return list(unique_pairs)

#generates board as 2d array of ints, where -1 are bombs
def gen_board (length, width, mines):
    mines = generate_unique_random_pairs(mines, length, width)
    print(mines)
    board = np.zeros((length, width)) 
    for x in range(length):
        for y in range((width)):
            if (x,y) in mines:
                board[x][y] = -1
            else: board[x][y] = amt_mines_touching(x, y, mines)
    return board


def gen_display_board (board, shown):
    disp_board = [[' ' for _ in range(len(board))] for _ in range(len(board[0]))]
    for coords in shown:
        x = coords[0]
        y = coords[1]
        disp_board[x][y] = int(board[x][y])
    return disp_board
def print_grid(grid):
    # Determine the maximum width needed for each column
    col_widths = [max(len(str(item)) for item in col) for col in zip(*grid)]

    # Print the header (optional, if you have one)
    # print("-" * (sum(col_widths) + len(col_widths) * 3 - 1)) # Adjust for padding and separators

    for row in grid:
        formatted_row = []
        for i, item in enumerate(row):
            formatted_row.append(f"{str(item):<{col_widths[i]}}")
        print(" | ".join(formatted_row))

def mine(x, y, board, shown):
    if [x, y] not in shown:
        shown.append([x, y]) 
        if(board[x][y] == 0):
            print("ZERO! LOOKING AT MINES AORUND")
            coords_around = [(x-1, y-1), (x, y-1), (x+1, y-1), 
                          (x-1, y),             (x+1, y), 
                          (x-1, y+1), (x, y+1), (x+1, y+1)]
            for coord in coords_around:
                if 0 <= coord[0] < len(board) \
                        and 0 <= coord[1] < len(board[0]) :
                    mine(coord[0], coord[1], board, shown)
##end mine()

board_l = 8
board_w = 8
bomb_amt = 10
board = gen_board(board_l, board_w, bomb_amt)
print (board)
shown_tiles = []
boom = False

while not boom:
    x_inp = int(input("x coord: "))
    y_inp = int(input("y coord: "))
    mine(x_inp, y_inp, board, shown_tiles)
    display_board = gen_display_board(board, shown_tiles)
    print_grid(display_board)
    if board[x_inp][y_inp] == -1:
        boom = True
        print("===========BOOM! GAME OVER=================")
