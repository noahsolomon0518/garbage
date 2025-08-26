

import numpy as np


# Tries a value for x and y pos
def try_value(board, row, col, value):
    # Check if can place value here
    board[row][col] = value

    if(row == len(board[0]) - 1 and col == len(board[0]) - 1):
        return board

    # If valid value then check next square
    next_row = row
    next_col = 0

    while board[next_row, next_col] != 999:
      

        if(col == len(board[0, :]) - 1):
            next_row += 1
            next_col = 0
        else:
            next_col += 1


    # Try values for next square
    for i in range(len(board[0, :])):
        if(i not in board[next_row, :] and i not in board[:, next_col]):
            found_solution = try_value(board, next_row, next_col, i)
            if isinstance(found_solution, np.ndarray):
                return found_solution


    #If none work then set board at row, col back to "X"
    board[row, col] = 999
    return None




def solve(board):
    # Find first empty square and find values
    row = 0
    col = 0

    while board[row, col] != 999:
        if(col == len(board[0, :]) - 1):
            row += 1
            col = 0
        else:
            col += 1

    # Try values for next square
    for i in range(len(board[0, :])):
        found_solution = try_value(board, row, col, i)
        if isinstance(found_solution, np.ndarray):
            return found_solution

    return None




if __name__ == "__main__":
    board = np.array([[999 for i in range(12)] for j in range(12)])
    print()
    print(solve(board))


    




