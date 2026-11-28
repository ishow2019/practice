from collections import deque


def _find(grid, char):
    return next(((r,c) for r,row in enumerate(grid)
                 for c,ch in enumerate(row) if ch == char), None)


def _neighbors(grid, r, c):
    rows, cols = len(grid), len(grid[0])
    for nr, nc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#':
            yield (nr,nc)


def _reconstruct(parents, end_state):
    path=[]
    cur=end_state
    while cur is not None:
        path.append((cur[0],cur[1]))
        cur=parents[cur]
    return list(reversed(path))


def SearchBFS(grid: list[str]):
    if not grid or not grid[0] or any(len(row)!=len(grid[0]) for row in grid):
        raise ValueError('rectangular nonempty grid required')
    start,end=_find(grid,'e'),_find(grid,'E')
    if start is None or end is None:
        raise ValueError('maze needs e start and E exit')
    parents={start:None}
    queue=deque([start])
    while queue:
        cur=queue.popleft()
        if cur == end:
            return _reconstruct(parents,cur)
        for nxt in _neighbors(grid,*cur):
            if nxt not in parents:
                parents[nxt]=cur
                queue.append(nxt)
    return None


def SearchWithWrapAndKeys(grid: list[str]):
    if not grid or not grid[0] or any(len(row)!=len(grid[0]) for row in grid):
        raise ValueError('rectangular nonempty grid required')
    start,end=_find(grid,'e'),_find(grid,'E')
    if start is None or end is None:
        raise ValueError('maze needs e start and E exit')
    initial=(start[0],start[1],0)
    parents={initial:None}
    queue=deque([initial])
    width=len(grid[0])
    while queue:
        r,c,keys=queue.popleft()
        cur=(r,c,keys)
        if (r,c)==end:
            return _reconstruct(parents,cur)
        candidates=list(_neighbors(grid,r,c))
        # InterviewDB mock rule: edge arrows grant an *additional* wrap move.
        if grid[r][c] == '<' and c == width-1 and grid[r][0] != '#':
            candidates.append((r,0))
        if grid[r][c] == '>' and c == 0 and grid[r][width-1] != '#':
            candidates.append((r,width-1))
        for nr,nc in candidates:
            ch=grid[nr][nc]
            if ch.isupper() and ch != 'E' and not (keys & (1 << (ord(ch)-ord('A')))):
                continue
            new_keys=keys
            if ch.islower() and ch != 'e':
                new_keys |= 1 << (ord(ch)-ord('a'))
            nxt=(nr,nc,new_keys)
            if nxt not in parents:
                parents[nxt]=cur
                queue.append(nxt)
    return None
