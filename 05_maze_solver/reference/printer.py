def PrintPath(grid: list[str], path: list[tuple[int, int]]) -> list[str]:
    if not path:
        return list(grid)
    out = [list(row) for row in grid]
    for row, col in path:
        if out[row][col] not in ('e', 'E'):
            out[row][col] = '*'
    return [''.join(row) for row in out]
