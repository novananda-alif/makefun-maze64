import os, glob
from collections import deque
def solve(grid, rows, cols):
    flat = ''.join(grid).upper()
    start = flat.find('S')
    end = flat.find('E')
    if start < 0 or end < 0:
        return -1
    dist = [-1] * (rows * cols)
    dist[start] = 0
    queue = deque([start])
    while queue:
        pos = queue.popleft()
        if pos == end:
            break
        row, col = divmod(pos, cols)
        nxt = dist[pos] + 1
        neighbours = ((pos - cols, row > 0), (pos + cols, row + 1 < rows),
                      (pos - 1, col > 0), (pos + 1, col + 1 < cols))
        for nb, ok in neighbours:
            if ok and dist[nb] < 0 and flat[nb] not in '#X':
                dist[nb] = nxt
                queue.append(nb)
    return dist[end]
def parse(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return []
    first = lines[0].split()
    cases, idx = (int(first[0]), 1) if len(first) == 1 else (1, 0)
    answers = []
    for _ in range(cases):
        if idx >= len(lines):
            break
        rows, cols = map(int, lines[idx].split()[:2])
        idx += 1
        grid = []
        while len(grid) < rows and idx < len(lines):
            row = lines[idx].replace(' ', '')
            idx += 1
            grid.append(row[:cols].ljust(cols, '#'))
        answers.append(str(solve(grid, rows, cols)))
    return answers
def main():
    os.makedirs('/output', exist_ok=True)
    for path in sorted(glob.glob('/input/*.in')):
        with open(path) as handle:
            answers = parse(handle.read())
        name = os.path.basename(path)[:-3] + '.out'
        with open('/output/' + name, 'w') as handle:
            handle.write('\n'.join(answers) + ('\n' if answers else ''))
main()
