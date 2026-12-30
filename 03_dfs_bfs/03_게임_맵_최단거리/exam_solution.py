# =====================================================================
#  [PGS 1844] 게임 맵 최단거리 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/1844
# =====================================================================

from collections import deque


def solution(maps):
    n, m = len(maps), len(maps[0])
    dist = [[0] * m for _ in range(n)]  # 0 : 미방문
    dist[0][0] = 1  # 시작 칸도 1칸
    queue = deque([(0, 0)])

    while queue:
        r, c = queue.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):  # 상하좌우
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m:
                if maps[nr][nc] == 1 and dist[nr][nc] == 0:
                    dist[nr][nc] = dist[r][c] + 1
                    queue.append((nr, nc))

    return dist[n - 1][m - 1] or -1
