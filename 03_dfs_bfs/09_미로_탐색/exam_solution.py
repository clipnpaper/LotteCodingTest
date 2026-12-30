# =====================================================================
#  [BOJ 2178] 미로 탐색 - 정답 코드
#  난이도 : 백준 실버 1
#  https://www.acmicpc.net/problem/2178
# =====================================================================

# [흐름도]
#   [큐] (0,0, 1칸)
#      ▼
#   ┌▶ (r, c, d) 꺼냄
#   │   ◇ 도착? ── 예 ──▶ [답] d
#   │   네 방향 중 '안쪽 & 미방문 & 길' 을 d+1 로 추가
#   └──── 큐가 빌 때까지

# BFS 큐
from collections import deque


def solution(maze):
    # 미로 크기
    n, m = len(maze), len(maze[0])
    # (행, 열, 지나온 칸 수)
    queue = deque([(0, 0, 1)])
    # 방문한 칸
    visited = {(0, 0)}

    # 탐색할 칸이 있는 동안
    while queue:
        # 가까운 칸부터
        r, c, d = queue.popleft()
        # 도착 지점
        if (r, c) == (n - 1, m - 1):
            # 최단 칸 수
            return d
        # 네 방향
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            # 미로 안이고 처음 가는 곳
            if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in visited:
                # 벽이 아닌 곳
                if maze[nr][nc] == "1":
                    # 큐에 넣을 때 방문 처리
                    visited.add((nr, nc))
                    # 한 칸 전진
                    queue.append((nr, nc, d + 1))

    # 문제 조건상 도달 가능해 여기는 오지 않는다
    return -1
