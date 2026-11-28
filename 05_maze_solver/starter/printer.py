def PrintPath(grid, path):
    out = [list(row) for row in grid]
    for row, col in path:
        out[row][col] = '*'  # P1 BUG: overwrites e and E.
    return [''.join(row) for row in out]
