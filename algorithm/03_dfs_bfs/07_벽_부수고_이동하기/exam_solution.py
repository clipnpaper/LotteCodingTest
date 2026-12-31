# =====================================================================
#  [BOJ 2206] 벽 부수고 이동하기 - 정답 코드
#  난이도 : 백준 골드 3
#  https://www.acmicpc.net/problem/2206
# =====================================================================

# [흐름도]
#   상태 = (행, 열, 벽 부순 횟수 0/1)
#      ▼
#   [큐] (0,0,0, 1칸)
#      ▼
#   ┌▶ 상태 꺼냄
#   │   ◇ 도착 칸? ── 예 ──▶ [답] dist
#   │   네 방향마다 (지도 밖이면 제외)
#   │       ├ 길 & 미방문          ─▶ 같은 broken 으로 이동
#   │       └ 벽 & 아직 안 부숨    ─▶ broken=1 로 이동
#   └──── 큐가 빌 때까지
#      ▼
#   [답] -1

# BFS 큐
from collections import deque


def solution(grid):
    # 행 수, 열 수
    n, m = len(grid), len(grid[0])
    # visited[r][c][broken] : 같은 칸도 벽을 부쉈는지에 따라 따로 기록
    visited = [[[False] * 2 for _ in range(m)] for _ in range(n)]
    # 시작 상태
    visited[0][0][0] = True
    # (행, 열, 부순 횟수, 지나온 칸 수)
    queue = deque([(0, 0, 0, 1)])

    # 확장할 상태가 있는 동안
    while queue:
        # 칸 수가 적은 상태부터
        r, c, broken, dist = queue.popleft()
        # 도착
        if (r, c) == (n - 1, m - 1):
            # 처음 도착한 값이 최단
            return dist
        # 네 방향
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            # 지도 밖이면
            if not (0 <= nr < n and 0 <= nc < m):
                # 무시
                continue
            # 길이고 이 상태로 처음 오는 칸
            if grid[nr][nc] == "0" and not visited[nr][nc][broken]:
                # 방문 표시
                visited[nr][nc][broken] = True
                # 벽을 더 부수지 않고 전진
                queue.append((nr, nc, broken, dist + 1))
            # 벽이지만 아직 부술 기회가 있다
            elif grid[nr][nc] == "1" and broken == 0:
                # 부순 상태(1)로 방문 표시
                visited[nr][nc][1] = True
                # 기회를 사용하고 전진
                queue.append((nr, nc, 1, dist + 1))

    # 도착 불가
    return -1
