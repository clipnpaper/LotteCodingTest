# =====================================================================
#  [PGS 1844] 게임 맵 최단거리 - 빈칸 채우기 (3칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/1844
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 3 3 -s
# =====================================================================

from collections import deque


def solution(maps):
    n, m = len(maps), len(maps[0])
    dist = [[0] * m for _ in range(n)]
    dist[0][0] = 1
    queue = deque([(0, 0)])

    while queue:
        r, c = queue.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            # TODO ① : 격자 범위 검사
            if __1__:
                # TODO ② : 길이고 처음 방문
                if __2__:
                    # TODO ③ : 거리 누적
                    dist[nr][nc] = __3__
                    queue.append((nr, nc))

    return dist[n - 1][m - 1] or -1
