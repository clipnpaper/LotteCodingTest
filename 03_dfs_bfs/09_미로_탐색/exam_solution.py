# =====================================================================
#  [BOJ 2178] 미로 탐색 - 정답 코드
#  난이도 : 백준 실버 1
#  https://www.acmicpc.net/problem/2178
# =====================================================================

from collections import deque


def solution(maze):
    n, m = len(maze), len(maze[0])
    queue = deque([(0, 0, 1)])  # (행, 열, 지나온 칸 수)
    visited = {(0, 0)}

    while queue:
        r, c, d = queue.popleft()
        if (r, c) == (n - 1, m - 1):
            return d
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in visited:
                if maze[nr][nc] == "1":
                    visited.add((nr, nc))
                    queue.append((nr, nc, d + 1))

    return -1
