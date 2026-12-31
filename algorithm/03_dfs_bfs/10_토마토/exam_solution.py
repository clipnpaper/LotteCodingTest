# =====================================================================
#  [BOJ 7576] 토마토 - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/7576
# =====================================================================

# [흐름도]
#   [시작] 익은 토마토 전부를 큐에
#      ▼
#   ┌▶ 토마토 꺼냄
#   │   네 방향의 안 익은(0) 토마토 → 값 = 현재+1, 큐에 추가
#   └──── 큐가 빌 때까지
#      ▼
#   ◇ 0 이 남았는가? ── 예 ──▶ [답] -1
#      │아니오
#      ▼
#   [답] 가장 큰 값 - 1

# BFS 큐
from collections import deque


def solution(box):
    # 상자 크기
    n, m = len(box), len(box[0])
    # 원본을 바꾸지 않도록 복사
    box = [row[:] for row in box]
    # 여러 시작점 BFS: 0일차에 익은 것 모두
    queue = deque((r, c) for r in range(n) for c in range(m) if box[r][c] == 1)

    # 더 퍼질 곳이 있는 동안
    while queue:
        # 먼저 익은 토마토부터
        r, c = queue.popleft()
        # 인접한 네 칸
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            # 상자 안의 안 익은 토마토
            if 0 <= nr < n and 0 <= nc < m and box[nr][nc] == 0:
                # 값이 곧 '익은 날 + 1'
                box[nr][nc] = box[r][c] + 1
                # 다음 날 주변에 영향을 준다
                queue.append((nr, nc))

    # 한 칸이라도 안 익었는지
    if any(0 in row for row in box):
        # 모두 익힐 수 없다
        return -1
    # 1부터 시작했으므로 1을 빼면 걸린 일수
    return max(max(row) for row in box) - 1
