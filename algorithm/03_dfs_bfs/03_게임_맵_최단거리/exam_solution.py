# =====================================================================
#  [PGS 1844] 게임 맵 최단거리 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/1844
# =====================================================================

# [흐름도]
#   [준비] dist 0 (미방문), 시작 칸 1, 큐=[(0,0)]
#      ▼
#   ┌▶ (r, c) 꺼냄
#   │   상하좌우 (nr, nc) 마다
#   │       ◇ 격자 안? → ◇ 길이고 미방문?
#   │            └ 예 ─▶ dist = 현재+1, 큐에 추가
#   └──── 큐가 빌 때까지
#      ▼
#   [답] 도착 칸의 dist (0 이면 -1)

# BFS 큐
from collections import deque


def solution(maps):
    # 행 수 n, 열 수 m
    n, m = len(maps), len(maps[0])
    # dist[r][c] : 시작에서 지나온 칸 수
    dist = [[0] * m for _ in range(n)]
    # 시작 칸도 1칸으로 센다
    dist[0][0] = 1
    # (행, 열)
    queue = deque([(0, 0)])

    # 탐색할 칸이 있는 동안
    while queue:
        # 가장 먼저 들어온 칸
        r, c = queue.popleft()
        # 네 방향
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            # 이웃 칸의 좌표
            nr, nc = r + dr, c + dc
            # 지도 밖은 제외
            if 0 <= nr < n and 0 <= nc < m:
                # 벽이 아니고 처음 가는 칸
                if maps[nr][nc] == 1 and dist[nr][nc] == 0:
                    # 현재 칸보다 1 증가
                    dist[nr][nc] = dist[r][c] + 1
                    # 다음에 이 칸에서 퍼져 나간다
                    queue.append((nr, nc))

    # 도착 칸이 0 이면 거짓이므로 -1 반환
    return dist[n - 1][m - 1] or -1
