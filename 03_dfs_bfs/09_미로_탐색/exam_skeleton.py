# =====================================================================
#  [BOJ 2178] 미로 탐색 - 빈칸 채우기 (4칸)
#  https://www.acmicpc.net/problem/2178
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 3 9 -s
# =====================================================================

from collections import deque


def solution(maze):
    n, m = len(maze), len(maze[0])
    queue = deque([(0, 0, 1)])
    visited = {(0, 0)}

    while queue:
        r, c, d = queue.popleft()
        # TODO ① : 도착 지점
        if __1__:
            return d
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in visited:
                # TODO ② : 지나갈 수 있는 칸
                if __2__:
                    # TODO ③ : 중복 삽입 방지
                    __3__
                    # TODO ④ : 한 칸 전진
                    queue.append((nr, nc, __4__))

    return -1
