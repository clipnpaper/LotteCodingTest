# =====================================================================
#  [BOJ 2206] 벽 부수고 이동하기 - 정답 코드
#  난이도 : 백준 골드 3
#  https://www.acmicpc.net/problem/2206
# =====================================================================

from collections import deque


def solution(grid):
    n, m = len(grid), len(grid[0])
    visited = [[[False] * 2 for _ in range(m)] for _ in range(n)]
    visited[0][0][0] = True
    queue = deque([(0, 0, 0, 1)])  # (행, 열, 벽을 부순 횟수, 칸 수)

    while queue:
        r, c, broken, dist = queue.popleft()
        if (r, c) == (n - 1, m - 1):
            return dist
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if not (0 <= nr < n and 0 <= nc < m):
                continue
            if grid[nr][nc] == "0" and not visited[nr][nc][broken]:  # 그냥 이동
                visited[nr][nc][broken] = True
                queue.append((nr, nc, broken, dist + 1))
            elif grid[nr][nc] == "1" and broken == 0:  # 벽을 부수고 이동
                visited[nr][nc][1] = True
                queue.append((nr, nc, 1, dist + 1))

    return -1
