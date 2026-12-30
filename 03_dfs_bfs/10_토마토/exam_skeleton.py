# =====================================================================
#  [BOJ 7576] 토마토 - 빈칸 채우기 (4칸)
#  https://www.acmicpc.net/problem/7576
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 3 10 -s
# =====================================================================

from collections import deque


def solution(box):
    n, m = len(box), len(box[0])
    box = [row[:] for row in box]
    # TODO ① : 출발점 조건
    queue = deque((r, c) for r in range(n) for c in range(m) if __1__)

    while queue:
        r, c = queue.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            # TODO ② : 익을 수 있는 토마토
            if 0 <= nr < n and 0 <= nc < m and __2__:
                # TODO ③ : 값에 날짜를 누적
                box[nr][nc] = __3__
                queue.append((nr, nc))

    # TODO ④ : 끝내 안 익은 것이 있는지
    if any(__4__ for row in box):
        return -1
    return max(max(row) for row in box) - 1
