from collections import deque


def SearchBFS(grid):
    # P2 BUG: no visited tracking, may loop on cyclic mazes.
    start = next(( (r,c) for r,row in enumerate(grid) for c,ch in enumerate(row)
                  if ch == 'e'), None)
    end = next(( (r,c) for r,row in enumerate(grid) for c,ch in enumerate(row)
                if ch == 'E'), None)
    if start is None or end is None:
        raise ValueError('need e and E')
    queue=deque([(start, [start])])
    examined=0
    while queue:
        (r,c),path=queue.popleft()
        if (r,c)==end:
            return path
        examined += 1
        if examined > 5000:  # demonstration guard against infinite looping
            raise RuntimeError('P2: uncontrolled revisits')
        for nr,nc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] != '#':
                queue.append(((nr,nc),path+[(nr,nc)]))
    return None


def SearchWithWrapAndKeys(grid):
    raise NotImplementedError('P3/P4: wrapping and key-aware BFS')
