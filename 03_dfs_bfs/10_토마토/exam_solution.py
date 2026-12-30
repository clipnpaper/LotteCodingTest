# =====================================================================
#  [BOJ 7576] 토마토 - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/7576
# =====================================================================

from collections import deque


def solution(box):
    n, m = len(box), len(box[0])
    box = [row[:] for row in box]  # 원본 보존
    # 익은 토마토 전부가 출발점
    queue = deque((r, c) for r in range(n) for c in range(m) if box[r][c] == 1)

    while queue:
        r, c = queue.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < n and 0 <= nc < m and box[nr][nc] == 0:
                box[nr][nc] = box[r][c] + 1
                queue.append((nr, nc))

    if any(0 in row for row in box):
        return -1
    # 1일째를 값 1 로 시작했으므로 1을 뺀다
    return max(max(row) for row in box) - 1
